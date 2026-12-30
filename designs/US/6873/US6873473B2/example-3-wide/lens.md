# Two-lens camera lens, wide angle position, f = 28.81 mm, F/10

- lens: US6873473B2/example-3-wide
- source: US6873473B2
- example: Example 3, wide angle position
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.81
- f_number: 10
- half_field_deg: 36.55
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
- Half field: 36.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.8245 | 2.508 | 1.5187 / 64.2 |  |
| 2 | 25.5 | 0.3 | air |  |
| 3 | infinity | 3.3692 | air | stop |
| 4 | -7.2215696732 | 1.7241 | 1.49354 / 57.4 | plastic, asphere |
| 5 | -6.4470093226 | 25.15 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -4.28189E-04 | 4.26948E-05 | -1.01596E-05 | 3.50162E-07 |
| 5 | 0 | -1.13785E-04 | 3.58426E-05 | -3.2274E-06 | 7.31344E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.81 | mm | 0.115 | printed | table |
| bf | back focus |  | 25.15 | mm | 0.101 | printed | table |
| lens_1_f | focal length of the first lens |  | 40 | mm | 0.16 | printed | text |
| lens_2_f | focal length of the second lens |  | 70.131 | mm | 0.281 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed indexes 1.517, 1.492 and 1.590 are those of the d line. The focal lengths of the
  patent follow only with the indexes of the e line, around which the patent weighs the colors:
  1.5187, 1.49354 (acrylic) and 1.595 (polystyrene).
- The film is bent to a cylinder with the radius 120 mm, hollow toward the lens, along the long side
  of the picture. A flat image plane is used here.
- The best focus is printed as -0.233 mm from the back focus.
- Stop: the exit pupil has a diameter of 3.11 in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
