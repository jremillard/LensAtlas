# Zoom lens, 12 elements, 1 to 11.4 mm, f/1.65 to 1.79

- lens: US5583699A/embodiment-8
- source: US5583699A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.4
- f_number: 1.65 to 1.79
- half_field_deg: 33.15 to 3.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear-focus zoom lens system". It has 12
elements and 1 aspheric surface. The focal length is 1 to 11.4 mm at f/1.65 to 1.79, with a half
field of 33.15 to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d18 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 33.15 | 0.21 | 5.81 | 1.61 | 1.02 | 0.8551451 |
| 2 | 3.1 | not given | not given | 3.43 | 2.59 | 0.9 | 1.71 | 0.8623227 |
| 3 | 11.4 | 1.79 | 3.3 | 5.58 | 0.45 | 1.31 | 1.31 | 0.8485421 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.1696 | 0.3061 | 1.84666 / 23.3 | element 1 |
| 2 | 7.7976 | 0.9628 | 1.51633 / 64.2 | element 2 |
| 3 | 23.2595 | 0.0408 | air |  |
| 4 | 13.4142 | 0.838 | 1.72 / 50.3 | element 3 |
| 5 | -61.4809 | 0.0408 | air |  |
| 6 | 5.8666 | 0.7968 | 1.72 / 50.3 | element 4 |
| 7 | 14.596 | d7 | air |  |
| 8 | 12.2119 | 0.1633 | 1.7725 / 49.6 | element 5 |
| 9 | 1.5441 | 0.7873 | air |  |
| 10 | -3.5821 | 0.1429 | 1.6968 / 55.5 | element 6 |
| 11 | 3.5821 | 0.2724 | air |  |
| 12 | 3.6512 | 0.4921 | 1.84666 / 23.8 | element 7 |
| 13 | 71.9571 | d13 | air |  |
| 14 | infinity | 0.2449 | air | stop |
| 15 | 3.3555 | 0.6246 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -8.2938 | 0.237 | air |  |
| 17 | -2.4818 | 0.2041 | 1.59551 / 39.2 | element 9 |
| 18 | -2.9772 | d18 | air |  |
| 19 | 4.9603 | 0.1633 | 1.78472 / 25.7 | element 10 |
| 20 | 1.7557 | 0.5777 | 1.51633 / 64.2 | element 11 |
| 21 | -12.4206 | 0.0306 | air |  |
| 22 | 3.9947 | 0.3996 | 1.51633 / 64.2 | element 12 |
| 23 | -12.9695 | d23 | air |  |
| 24 | infinity | 1.0204 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -2.52796E-03 | 2.98987E-04 | 4.75191E-04 | -1.59625E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.0109 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 3.1 | mm | 0.0337 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 11.4 | mm | 0.124 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficient a_2 of surface 15 is printed as +2.52796D-03. It is taken with a minus sign: only
  so does the light from the middle of the picture meet in one place (2.7 instead of 20 thousandths
  of the focal length at the wide end).
- The focal lengths follow within 0.9 % only, though the printed focal lengths of lens groups 1, 2
  and 4 agree. A digit in the third group or in a space is probably misprinted; which one is not
  known.
- All lengths are printed for a focal length of 1 at the wide end.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0027 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
