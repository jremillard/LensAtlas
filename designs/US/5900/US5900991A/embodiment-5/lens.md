# Zoom lens, embodiment 5

- lens: US5900991A/embodiment-5
- source: US5900991A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.079 to 57.907
- f_number: 4.12 to 8.23
- half_field_deg: 36.51 to 20.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact wide-angle zoom lens
system". It has 5 elements and 2 aspheric surfaces. The focal length is 29.079 to 57.907 mm at
f/4.12 to 8.23, with a half field of 36.51 to 20.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 29.079 | 4.12 | 36.51 | 6.918 | 10.606 |
| 2 | 57.907 | 8.23 | 20.5 | 1.6 | 38.03 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.171 | 1.4 | 1.835 / 42.98 | element 1 |
| 2 | -102.932 | 0.6 | air | asphere |
| 3 | 23.912 | 3.59 | 1.497 / 81.61 | element 2 |
| 4 | -12.837 | 0.21 | air |  |
| 5 | 173.597 | 4.5 | 1.497 / 81.61 | element 3 |
| 6 | -13.928 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -37.595 | 1.69 | 1.69895 / 30.05 | element 4, asphere |
| 9 | -18.312 | 3.65 | air |  |
| 10 | -8.237 | 1.2 | 1.8042 / 46.5 | element 5 |
| 11 | -58.018 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 500 | 2.574242567356E-04 | -3.688061029487E-07 | 2.424354264061E-07 |
| 8 | -21.2707775219 | 3.882667872287E-05 | 7.718849684672E-07 | 9.883290934616E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.079 | mm | 0.116 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.606 | mm | 0.174474 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 57.907 | mm | 0.232 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 38.03 | mm | 0.347442 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
