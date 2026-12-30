# Triplet with a diffractive surface, embodiment 2, 50 mm, f/4

- lens: US6101035A/embodiment-2
- source: US6101035A
- example: Embodiment 2, tables 3 and 11 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 4
- half_field_deg: 23.5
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
- Diffractive surface: it adds the optical path φ(r) = C2 r^2 + C4 r^4 in mm at the design
  wavelength of 587.56 nm, first order. At another wavelength λ the path is φ λ / 587.56. A
  negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.195 | 4.16 | 1.801 / 35 | element 1, diffractive |
| 2 | 23.402 | 3.88 | air |  |
| 3 | -29.76 | 1.2 | 1.6765 / 37.5 | element 2 |
| 4 | 17.601 | 1.07 | air |  |
| 5 | 29.582 | 3 | 1.804 / 46.6 | element 3 |
| 6 | -26.269 | 42 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 |
|---|---|---|
| 1 | -7.256366E-04 | -7.080098E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | Embodiment 2, tables 3 and 11 in text.md |
| bf | paraxial focus from the last surface |  | 42 | mm | 0.05 | printed | Embodiment 2, tables 3 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the stop is not printed. The text prefers lens types with the stop behind the second
  element, and there the light of the field meets best, so surface 4 is used for drawings and ray
  traces.
- Surface 1 is diffractive. Table 11 gives its terms in wavelengths: P2 -1.235, P4 -0.001205, P6 0.
  They are multiplied here by 0.58756 x 10^-3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
