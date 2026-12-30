# Two-lens camera lens, wide angle position, f = 28.8 mm, F/10

- lens: US6873473B2/example-4-wide
- source: US6873473B2
- example: Example 4, wide angle position
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.8
- f_number: 10
- half_field_deg: 36.52
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Kodak for a simple 35 mm camera with two focal lengths. The first glass lens and
the stop stay in place, and one of two plastic lenses is swung in behind it. The table here is the
wide angle position.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.52 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.2817 | 2.4831 | 1.5187 / 64.2 |  |
| 2 | 18.7 | 0.3 | air |  |
| 3 | infinity | 2.4529 | air | stop |
| 4 | -8.0303224978 | 1.6785 | 1.49354 / 57.4 | plastic, asphere |
| 5 | -7.0125543657 | 25.32 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.05809E-03 | 4.26807E-04 | -8.80093E-05 | -6.89681E-06 | 3.68912E-06 | -3.95997E-07 | 1.42E-08 |
| 5 | 0 | 3.33729E-04 | -2.16354E-04 | 6.98542E-05 | -1.15044E-05 | 9.57627E-07 | -3.98302E-08 | 6.65202E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.8 | mm | 0.115 | printed | table |
| bf | back focus |  | 25.32 | mm | 0.101 | printed | table |
| lens_1_f | focal length of the first lens |  | 40 | mm | 0.16 | printed | text |
| lens_2_f | focal length of the second lens |  | 72.521 | mm | 0.29 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed indexes 1.517, 1.492 and 1.590 are those of the d line. The focal lengths of the
  patent follow only with the indexes of the e line, around which the patent weighs the colors:
  1.5187, 1.49354 (acrylic) and 1.595 (polystyrene).
- The film is bent to a cylinder with the radius 120 mm, hollow toward the lens, along the long side
  of the picture. A flat image plane is used here.
- The best focus is printed as 0.183 mm from the back focus.
- Stop: the exit pupil has a diameter of 2.92 in the patent.
- The lens length is printed as 7.9144. The surfaces add up to exactly 1 mm less. Focal lengths and
  back focus fit the table, so the printed length is taken for the misprint.
- The table was read by an AI from the text of the patent and traced before it was taken.
