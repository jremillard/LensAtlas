# Digital still camera lens, 5 elements, 1 mm, f/2.5

- lens: US6236521B1/example-7
- source: US6236521B1
- example: Numerical Example 7 in text.md
- type: digital still camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 34.85
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a digital still camera by Canon Kabushiki Kaisha, almost telecentric on the side of the
sensor. It has 5 elements.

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
- Half field: 34.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.174 | 0.15 | 1.772499 / 49.6 | element 1 |
| 2 | 0.87 | 1.3 | air | asphere |
| 3 | 0.932 | 0.43 | 1.743997 / 44.8 | element 2 |
| 4 | -19.264 | 0.09 | air |  |
| 5 | infinity | 0.43 | air | stop |
| 6 | -0.576 | 0.11 | 1.84666 / 23.8 | element 3 |
| 7 | 1.679 | 0.54 | 1.6779 / 55.3 | element 4 |
| 8 | -0.87 | 0.04 | air |  |
| 9 | 1.551 | 0.39 | 1.772499 / 49.6 | element 5, asphere |
| 10 | -7.189 | 0.22 | air |  |
| 11 | infinity | 0.74 | 1.51633 / 64.2 | cover glass and filter of the sensor |
| 12 | infinity | 0.356 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.46698E-02 | -1.5815E-01 | -5.05301E-02 | 0 |
| 9 | 0 | -6.95675E-02 | -3.59198E-02 | 3.48474E-02 | -1.07646E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | Numerical Example 7 in text.md |
| bf | paraxial focus from the last surface |  | 0.356 | mm | 0.02 | printed | Numerical Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed for a focal length of 1.
- Radius 8 is printed as "31 0.870". It is read as -0.870: only so does the printed focal length
  follow.
- D of surface 2 is printed as "-5.05301e02". It is read as -5.05301e-02.
- The printed total length from surface 1 to the image is 4.796 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
