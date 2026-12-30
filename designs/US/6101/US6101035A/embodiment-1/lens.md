# Triplet with a diffractive surface, embodiment 1, 50 mm, f/3.5

- lens: US6101035A/embodiment-1
- source: US6101035A
- example: Embodiment 1, tables 1 and 11 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 3.5
- half_field_deg: 23.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi (Pentax), from the patent "Triplet lens system with diffractive lens
features". It is a simple triplet, positive, negative, positive. One of its faces also carries fine
rings like a Fresnel lens, with steps of one wavelength. They bend the colors the other way round
than glass does, so cheap plastic or ordinary glass is enough. All three lenses of this one are made
of the same plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r^2 + C4 r^4 + C6 r^6 in mm at the
  design wavelength of 587.56 nm, first order. At another wavelength λ the path is φ λ / 587.56. A
  negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.842 | 4.93 | 1.52538 / 56.3 | element 1, asphere |
| 2 | 246.997 | 3.44 | air |  |
| 3 | -31.49 | 1.2 | 1.52538 / 56.3 | element 2, asphere |
| 4 | 15.878 | 4.07 | air | diffractive |
| 5 | 42.552 | 2.5 | 1.52538 / 56.3 | element 3, asphere |
| 6 | -23.841 | 40.77 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -2.60528E-06 | 0 |
| 3 | 0 | 9.93699E-07 | 6.47043E-09 |
| 5 | 0 | 8.7E-08 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 4 | -1.247390E-03 | -1.237401E-06 | -2.415459E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | Embodiment 1, tables 1 and 11 in text.md |
| bf | paraxial focus from the last surface |  | 40.77 | mm | 0.05 | printed | Embodiment 1, tables 1 and 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the stop is not printed. The text prefers lens types with the stop behind the second
  element, and there the light of the field meets best, so surface 4 is used for drawings and ray
  traces.
- Surface 4 is diffractive. Table 11 gives its terms in wavelengths: P2 -2.123, P4 -0.002106, P6
  -4.111e-06. They are multiplied here by 0.58756 x 10^-3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
