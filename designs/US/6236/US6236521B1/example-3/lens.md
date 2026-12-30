# Digital still camera lens, 5 elements, 1 mm, f/2.5

- lens: US6236521B1/example-3
- source: US6236521B1
- example: Numerical Example 3 in text.md
- type: digital still camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 24.55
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
- Half field: 24.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.143 | 0.1 | 1.772499 / 49.6 | element 1 |
| 2 | 0.686 | 0.43 | air |  |
| 3 | 0.862 | 0.29 | 1.743997 / 44.8 | element 2 |
| 4 | -2.521 | 0.07 | air |  |
| 5 | infinity | 0.54 | air | stop |
| 6 | -0.436 | 0.07 | 1.84666 / 23.8 | element 3 |
| 7 | 9.048 | 0.31 | 1.696797 / 55.5 | element 4 |
| 8 | -0.949 | 0.03 | air |  |
| 9 | 3.504 | 0.37 | 1.772499 / 49.6 | element 5 |
| 10 | -0.944 | 0.29 | air | asphere |
| 11 | infinity | 0.49 | 1.51633 / 64.2 | cover glass and filter of the sensor |
| 12 | infinity | 0.721 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 2.54127E-01 | 4.98937E-02 | 3.6113E-01 | -4.06567E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | Numerical Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 0.721 | mm | 0.02 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed for a focal length of 1.
- The printed total length from surface 1 to the image is 3.711 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
