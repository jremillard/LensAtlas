# Wide-angle lens, 4 elements, 2.063 mm, f/2.05

- lens: US9939610B2/embodiment-6
- source: US9939610B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.063
- f_number: 2.05
- half_field_deg: 58.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single
focal length lens system, camera, and automobile". It has 4 elements and 5 aspheric surfaces. The
focal length is 2.063 mm at f/2.05, with a half field of 58.5 degrees.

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
- Half field: 58.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -104.4047 | 0.7853 | 1.5336 / 56.2 | element 1, asphere |
| 2 | 1.2885 | 1.2601 | air | asphere |
| 3 | 9.8078 | 2.434 | 1.84666 / 23.8 | element 2 |
| 4 | -5.6828 | 0.05 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 3.0861 | 0.7035 | 1.6345 / 23.9 | element 3, asphere |
| 7 | 0.8501 | 2.9625 | 1.5336 / 56.2 | element 4, asphere |
| 8 | -2.4597 | 2.598 | air | asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.1 |  |
| 10 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 793.198 | -6.88724E-03 | 7.02815E-04 | -2.0975E-05 | 0 | 0 |
| 2 | -0.622825 | -8.16408E-03 | -7.77818E-03 | 1.15007E-03 | 0 | 0 |
| 6 | -4.44965 | -4.49863E-03 | 8.75524E-03 | -5.8504E-03 | 2.06144E-03 | 0 |
| 7 | -0.842346 | -1.11613E-01 | -3.49974E-02 | 6.32611E-02 | -3.54244E-02 | 7.17991E-03 |
| 8 | -4.10766 | -9.65269E-03 | 3.41264E-03 | 4.78463E-04 | -1.01991E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.063 | mm | 0.00825 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 58.5 deg | 2.2118 | mm | 0.0442 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
