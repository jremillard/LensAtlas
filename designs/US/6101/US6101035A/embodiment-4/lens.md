# Triplet with a diffractive surface, embodiment 4, 50 mm, f/4

- lens: US6101035A/embodiment-4
- source: US6101035A
- example: Embodiment 4, tables 5 and 11 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 4
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi (Pentax), from the patent "Triplet lens system with diffractive lens
features". It is a simple triplet, positive, negative, positive. One of its faces also carries fine
rings like a Fresnel lens, with steps of one wavelength. They bend the colors the other way round
than glass does, so cheap plastic or ordinary glass is enough.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r^2 + C4 r^4 + C6 r^6 in mm at the
  design wavelength of 587.56 nm, first order. At another wavelength λ the path is φ λ / 587.56. A
  negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.758 | 5.12 | 1.7725 / 49.6 | element 1 |
| 2 | 22.017 | 2.2 | air |  |
| 3 | -23.262 | 1.2 | 1.54358 / 55.6 | element 2, diffractive |
| 4 | 16.739 | 1.24 | air |  |
| 5 | 28.72 | 2.3 | 1.6393 / 44.9 | element 3 |
| 6 | -21.818 | 42.55 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 3 | -1.782657E-03 | 3.588816E-06 | -4.838557E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | Embodiment 4, tables 5 and 11 in text.md |
| bf | paraxial focus from the last surface |  | 42.55 | mm | 0.05 | printed | Embodiment 4, tables 5 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the stop is not printed. The text prefers lens types with the stop behind the second
  element, and there the light of the field meets best, so surface 4 is used for drawings and ray
  traces.
- Surface 3 is diffractive. Table 11 gives its terms in wavelengths: P2 -3.034, P4 0.006108, P6
  -8.235e-06. They are multiplied here by 0.58756 x 10^-3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
