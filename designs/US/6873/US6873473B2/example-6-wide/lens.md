# Two-lens camera lens, wide angle position, f = 28.81 mm, F/10

- lens: US6873473B2/example-6-wide
- source: US6873473B2
- example: Example 6, wide angle position
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.81
- f_number: 10
- half_field_deg: 35.87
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
- Half field: 35.87 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.954 | 2.5382 | 1.5187 / 64.2 |  |
| 2 | -100 | 2.6508 | air |  |
| 3 | infinity | 1.2263 | air | stop |
| 4 | -6.0553921844 | 2.5 | 1.49354 / 57.4 | plastic, asphere |
| 5 | -5.7964572865 | 27.27 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.41911E-03 | 1.25105E-03 | -8.86266E-04 | 3.83751E-04 | -8.8504E-05 | 1.05047E-05 | -5.3105E-07 |
| 5 | 0 | 3.78557E-04 | -1.6889E-04 | 4.51695E-05 | -4.81651E-06 | 1.57973E-07 | 1.15974E-08 | -7.64399E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.81 | mm | 0.115 | printed | table |
| bf | back focus |  | 27.27 | mm | 0.109 | printed | table |
| lens_1_f | focal length of the first lens |  | 40 | mm | 0.16 | printed | text |
| lens_2_f | focal length of the second lens |  | 65.496 | mm | 0.262 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed indexes 1.517, 1.492 and 1.590 are those of the d line. The focal lengths of the
  patent follow only with the indexes of the e line, around which the patent weighs the colors:
  1.5187, 1.49354 (acrylic) and 1.595 (polystyrene).
- The film is bent to a cylinder with the radius 120 mm, hollow toward the lens, along the long side
  of the picture. A flat image plane is used here.
- The best focus is printed as 0.372 mm from the back focus.
- Stop: the exit pupil has a diameter of 3.13 in the patent.
- The lens length is printed as 9.9153. The surfaces add up to exactly 1 mm less. Focal lengths and
  back focus fit the table, so the printed length is taken for the misprint.
- The table was read by an AI from the text of the patent and traced before it was taken.
