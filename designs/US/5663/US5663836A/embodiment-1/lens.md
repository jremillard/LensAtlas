# Zoom lens, 5 elements, 35 to 70 mm, f/4.6 to 6.67

- lens: US5663836A/embodiment-1
- source: US5663836A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 4.6 to 6.67
- half_field_deg: 31.68 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system comprising two
lens units". It has 5 elements and 3 aspheric surfaces. The focal length is 35 to 70 mm at f/4.6 to
6.67, with a half field of 31.68 to 17.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 35 | 4.6 | 31.68 | 26.615 | 43.30641 |
| 2 | 49.5 | 5.45 | 23.575 | 12.905 | 53.300091 |
| 3 | 70 | 6.67 | 17.15 | 3.214 | 67.428124 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.307 | 1.8 | 1.72 / 46.03 | element 1, asphere |
| 2 | 17.098 | 6.36 | air |  |
| 3 | 20.275 | 3 | 1.78472 / 25.68 | element 2 |
| 4 | 27.269 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 15.141 | 7.77 | 1.58913 / 61.18 | element 3, asphere |
| 7 | -16.645 | 1.5 | 1.5927 / 35.29 | element 4 |
| 8 | 150.176 | 4.66 | air |  |
| 9 | -196.371 | 1.8 | 1.6779 / 50.72 | element 5, asphere |
| 10 | 101.135 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0194 | 1.2526E-06 | 1.9987E-09 | 6.5313E-12 | 0 |
| 6 | -0.0603 | 4.0635E-06 | 2.0012E-09 | 5.0181E-10 | 1.6818E-12 |
| 9 | 0.6594 | -8.5593E-05 | 9.025E-08 | -2.3955E-08 | 2.5014E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.3 | mm | 0.173 | printed | lens table of Embodiment 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 31.68 deg, position 1 | 5.853 | mm | 0.117 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.3 | mm | 0.213 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.4 | mm | 0.27 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 20.5776). The
  patent means something else, or the number was misread.
