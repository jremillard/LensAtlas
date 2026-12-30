# Two-lens camera lens, wide angle position, f = 28.81 mm, F/10

- lens: US6873473B2/example-5-wide
- source: US6873473B2
- example: Example 5, wide angle position
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.81
- f_number: 10
- half_field_deg: 36.51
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
- Half field: 36.51 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.2156 | 2.5355 | 1.5187 / 64.2 |  |
| 2 | -76 | 2.1037 | air |  |
| 3 | infinity | 1.2977 | air | stop |
| 4 | -5.9425244973 | 2.5 | 1.49354 / 57.4 | plastic, asphere |
| 5 | -5.7302465794 | 27.81 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -7.84385E-04 | 1.40733E-04 | 3.23412E-05 | -5.06861E-06 |
| 5 | 0 | 1.2749E-04 | -1.64813E-05 | 5.86203E-06 | -1.77061E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.81 | mm | 0.115 | printed | table |
| bf | back focus |  | 27.81 | mm | 0.111 | printed | table |
| lens_1_f | focal length of the first lens |  | 40 | mm | 0.16 | printed | text |
| lens_2_f | focal length of the second lens |  | 66.395 | mm | 0.266 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed indexes 1.517, 1.492 and 1.590 are those of the d line. The focal lengths of the
  patent follow only with the indexes of the e line, around which the patent weighs the colors:
  1.5187, 1.49354 (acrylic) and 1.595 (polystyrene).
- The film is bent to a cylinder with the radius 120 mm, hollow toward the lens, along the long side
  of the picture. A flat image plane is used here.
- The best focus is printed as 0.166 mm from the back focus.
- Stop: the exit pupil has a diameter of 3.2 in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
