# Digital still camera lens, 5 elements, 1 mm, f/2.5

- lens: US6236521B1/example-5
- source: US6236521B1
- example: Numerical Example 5 in text.md
- type: digital still camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 46.85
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
- Half field: 46.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.74 | 0.33 | 1.772499 / 49.6 | element 1, asphere |
| 2 | 1.338 | 2.33 | air |  |
| 3 | 1.161 | 0.6 | 1.567322 / 42.8 | element 2, asphere |
| 4 | -4.006 | 0.33 | air |  |
| 5 | infinity | 0.33 | air | stop |
| 6 | -0.747 | 0.23 | 1.84666 / 23.8 | element 3 |
| 7 | 2.537 | 0.83 | 1.696797 / 55.5 | element 4 |
| 8 | -1.207 | 0.07 | air |  |
| 9 | 1.832 | 0.8 | 1.563839 / 60.7 | element 5, asphere |
| 10 | -3.531 | 0.17 | air |  |
| 11 | infinity | 1.13 | 1.51633 / 64.2 | cover glass and filter of the sensor |
| 12 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.8986E-02 | -2.9731E-03 | 2.60021E-04 | 0 |
| 3 | 0 | 5.12444E-03 | -1.59078E-02 | -9.71925E-02 | 0 |
| 9 | 0 | -7.18366E-02 | 1.84468E-02 | -5.98903E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | Numerical Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 0.42 | mm | 0.02 | printed | Numerical Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed for a focal length of 1.
- The printed total length from surface 1 to the image is 7.570 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
