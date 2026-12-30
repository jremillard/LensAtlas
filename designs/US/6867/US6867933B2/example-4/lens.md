# Wide-angle lens for a digital camera that crops the picture, 5.31 mm, f/1.8, 100 degrees, example 4

- lens: US6867933B2/example-4
- source: US6867933B2
- example: Example 4, table 4 in text.md
- type: wide-angle camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.31
- f_number: 1.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by Minolta Co., Ltd. from the patent "Image-taking apparatus, and camera
and camera system incorporating it". It has 6 elements and 3 aspheric surfaces. The focal length is
5.31 mm at f/1.8, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.67 | 5.811 | 1.493 / 58.34 | element 1, asphere |
| 2 | 4.378 | 6.583 | air | asphere |
| 3 | 17.799 | 3.259 | 1.81774 / 43.04 | element 2 |
| 4 | -11.576 | 0.305 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 5.339 | 2.627 | 1.66132 / 55.39 | element 3 |
| 7 | -6.489 | 1 | 1.81004 / 22.89 | element 4 |
| 8 | 7.866 | 2.194 | air |  |
| 9 | 4.092 | 1.68 | 1.493 / 58.34 | element 5 |
| 10 | 6.14 | 0.64 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.2 | element 6 |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.07155E-03 | -1.34506E-05 | 6.30511E-07 | -5.27525E-09 |
| 2 | 0 | -2.76477E-03 | -8.5862E-05 | 1.06786E-05 | -4.4956E-07 |
| 10 | 0 | -1.56071E-02 | 2.32751E-03 | -2.51642E-04 | 1.34181E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.31 | mm | 0.0212 | printed | Example 4, table 4 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.03 | printed | Example 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last plate is the cover glass of the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
