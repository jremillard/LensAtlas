# Zoom lens, 8 elements, 15.4 to 34.99 mm, f/3 to 5.7

- lens: US4936661A/table-vii
- source: US4936661A
- example: Table VII in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.4 to 34.99
- f_number: 3 to 5.7
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Opcon Associates, Inc. from the patent "Zoom lens with short back focal length". It
has 8 elements with spherical surfaces only. The focal length is 15.4 to 34.99 mm at f/3 to 5.7. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: 1.5 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d13 | d15 |
|---|---|---|---|---|---|
| 1 | 15.4 | 3 | 6.38 | 0.39 | 1.365703 |
| 2 | 21.88 | not given | 3.09 | 8.78 | 1.404666 |
| 3 | 34.99 | 5.7 | 0.16 | 25.83 | 1.431957 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.158 | 0.76 | 1.7479 / 44.6 | element 1 |
| 2 | 11.182 | 3.2 | 1.643 / 59.9 | element 2 |
| 3 | -9.424 | 0.01 | air |  |
| 4 | -124.66 | 1.6 | 1.7162 / 53.7 | element 3 |
| 5 | -14.943 | 0.01 | air |  |
| 6 | 22.372 | 2.2 | 1.5498 / 62.6 | element 4 |
| 7 | -21.169 | d7 | air |  |
| 8 | -31.047 | 1.8 | 1.4891 / 70.2 | element 5 |
| 9 | -13.987 | 0.13 | air |  |
| 10 | -40.796 | 0.57 | 1.8083 / 46.3 | element 6 |
| 11 | 65.847 | 5.75 | air |  |
| 12 | -9.6 | 0.4 | 1.8108 / 40.1 | element 7 |
| 13 | -23.928 | d13 | air |  |
| 14 | 25.924 | 2.28 | 1.5187 / 64 | element 8 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.4 | mm | 0.0616 | printed | Table VII in text.md |
| f_2 | focal length | position 2 | 21.88 | mm | 0.0875 | printed | Table VII in text.md |
| f_3 | focal length | position 3 | 34.99 | mm | 0.14 | printed | Table VII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent says that this lens is scaled for a picture diagonal of 11 mm; half of that is
  used.
- The patent gives refractive indices and Abbe numbers for the e line (546.1 nm).
- The lenses are scaled for a picture diagonal of 11 mm.
- Surfaces 14 and 15 are a plano-convex field lens close to the image. The table prints no distance
  behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.
