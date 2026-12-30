# Two-lens camera lens, telephoto position, f = 46.45 mm, F/11

- lens: US6873473B2/example-4-telephoto
- source: US6873473B2
- example: Example 4, telephoto position
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.45
- f_number: 11
- half_field_deg: 24.35
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Kodak for a simple 35 mm camera with two focal lengths. The first glass lens and
the stop stay in place, and one of two plastic lenses is swung in behind it. The table here is the
position with the longer focal length.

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
- Half field: 24.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.2817 | 2.4831 | 1.5187 / 64.2 |  |
| 2 | 18.7 | 0.3 | air |  |
| 3 | infinity | 2.4529 | air | stop |
| 4 | -26.9900142345 | 1.6785 | 1.595 / 30.9 | plastic, asphere |
| 5 | -32.8819734445 | 39.12 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 2.35494E-04 | -7.65443E-07 | 3.60128E-07 | -9.27079E-08 |
| 5 | 0 | 3.45056E-04 | 9.31367E-08 | 4.67614E-07 | -3.95774E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.45 | mm | 0.186 | printed | table |
| bf | back focus |  | 39.12 | mm | 0.156 | printed | table |
| lens_1_f | focal length of the first lens |  | 40 | mm | 0.16 | printed | text |
| lens_2_f | focal length of the second lens |  | -283.278 | mm | 1.13 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed indexes 1.517, 1.492 and 1.590 are those of the d line. The focal lengths of the
  patent follow only with the indexes of the e line, around which the patent weighs the colors:
  1.5187, 1.49354 (acrylic) and 1.595 (polystyrene).
- The film is bent to a cylinder with the radius 120 mm, hollow toward the lens, along the long side
  of the picture. A flat image plane is used here.
- The best focus is printed as -0.018 mm from the back focus.
- Stop: the exit pupil has a diameter of 3.98 in the patent.
- The lens length is printed as 7.9144. The surfaces add up to exactly 1 mm less. Focal lengths and
  back focus fit the table, so the printed length is taken for the misprint.
- The last term of surface 5 (S_6 in the patent) is printed as "-0.395774-07"; -0.395774E-07 is
  taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
