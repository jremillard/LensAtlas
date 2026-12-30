# Two-lens camera lens, telephoto position, f = 46.47 mm, F/11

- lens: US6873473B2/example-2-telephoto
- source: US6873473B2
- example: Example 2, telephoto position
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.47
- f_number: 11
- half_field_deg: 24.64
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
- Half field: 24.64 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.7488 | 2.499 | 1.5187 / 64.2 |  |
| 2 | infinity | 2.161 | air |  |
| 3 | infinity | 1.664 | air | stop |
| 4 | -8.5823458057 | 2.5 | 1.49354 / 57.4 | plastic, asphere |
| 5 | -9.6702867385 | 42.03 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.604447E-04 | -1.543348E-07 | 4.61137E-06 | -2.947564E-07 |
| 5 | 0 | 2.667438E-04 | 1.049829E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.47 | mm | 0.186 | printed | table |
| bf | back focus |  | 42.03 | mm | 0.168 | printed | table |
| lens_1_f | focal length of the first lens |  | 40 | mm | 0.16 | printed | text |
| lens_2_f | focal length of the second lens |  | -642.625 | mm | 2.57 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed indexes 1.517, 1.492 and 1.590 are those of the d line. The focal lengths of the
  patent follow only with the indexes of the e line, around which the patent weighs the colors:
  1.5187, 1.49354 (acrylic) and 1.595 (polystyrene).
- The film is bent to a cylinder with the radius 120 mm, hollow toward the lens, along the long side
  of the picture. A flat image plane is used here.
- The best focus is printed as 0.138 mm from the back focus.
- Stop: the exit pupil has a diameter of 4.27 in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
