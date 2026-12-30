# Camera lens, 4 elements, 2.004 mm, f/2.07

- lens: US9939610B2/embodiment-7
- source: US9939610B2
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.004
- f_number: 2.07
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single focal
length lens system, camera, and automobile". It has 4 elements and 3 aspheric surfaces. The focal
length is 2.004 mm at f/2.07.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.5336 / 56.2 | element 1 |
| 2 | 2.585 | 1.9323 | air |  |
| 3 | -2.7288 | 2 | 1.84666 / 23.8 | element 2 |
| 4 | -3.2964 | 0.2148 | air |  |
| 5 | infinity | 0.395 | air | stop |
| 6 | 2.4046 | 3.3408 | 1.5336 / 56.2 | element 3, asphere |
| 7 | -0.7866 | 1.0843 | 1.6345 / 23.9 | element 4, asphere |
| 8 | -2.584 | 2.1187 | air | asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.1 |  |
| 10 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | -0.423314 | 1.34859E-03 | -5.06936E-03 | 1.69123E-03 | 1.70678E-03 | -1.4972E-04 | -6.88557E-04 | 1.9005E-04 |
| 7 | -0.929601 | 8.95725E-02 | -5.39842E-02 | 8.31992E-02 | -5.31253E-02 | 1.02294E-02 | -4.36706E-04 | 2.87665E-04 |
| 8 | -1.45933 | 2.38184E-02 | -1.18161E-03 | 2.11442E-03 | -8.08591E-04 | 8.70251E-05 | 9.13405E-06 | 1.822E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.004 | mm | 0.00802 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
