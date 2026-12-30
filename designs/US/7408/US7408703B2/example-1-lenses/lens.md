# All-round camera, middle picture through lenses

- lens: US7408703B2/example-1-lenses
- source: US7408703B2
- example: Example 1, table 2 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.75
- f_number: 1.94
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

One half of a camera that sees the whole half space. Lenses in the hole of the second mirror see the
middle, up to 30 degrees off the axis. The camera lens behind them is shared with the two mirrors
that make the ring picture around it. By Matsushita Electric Industrial Co., Ltd., from the patent
"Wide-angle imaging optical system and wide-angle imaging apparatus surveillance imaging apparatus
vehicle-mounted imaging apparatus and projection apparatus using the wide-angle imaging optical
system".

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
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.051 | 0.44 | 1.84666 / 23.8 | element 1 |
| 2 | 1.522 | 1.76 | air |  |
| 3 | 3.826 | 1.1 | 1.5168 / 64.2 | element 2 |
| 4 | -5.316 | 3.68 | air |  |
| 5 | infinity | 0.15 | air | stop |
| 6 | -1.292 | 1.1 | 1.84666 / 23.8 | element 3 |
| 7 | 1.867 | 1.69 | 1.72916 / 54.7 | cemented, element 4 |
| 8 | -3.223 | 0.11 | air |  |
| 9 | 5.759 | 1.62 | 1.72916 / 54.7 | element 5 |
| 10 | -6.777 | 0.11 | air |  |
| 11 | 3.97 | 1.62 | 1.52404 / 56.4 | element 6, asphere |
| 12 | -11.959 | 0.37 | air | asphere |
| 13 | infinity | 2 | 1.5168 / 64.2 | plane plate |
| 14 | infinity | 1.0532 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.814 | -1.304E-03 | -3.388E-03 | 4.371E-04 | -7.611E-05 |
| 12 | 7.287 | -1.214E-02 | 6.983E-04 | -2.812E-04 | 1.681E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 0.75 | mm | 0.009 | printed | Example 1, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface numbers of the patent: b1, b2, b3, b4, b10, b11, b12, b13, b14, b15, b16, b17, b18, b19.
- The image distance is not printed. The paraxial focus of the mirrors lies 1.03 mm, that of the
  lenses 1.05 mm behind the last surface; both make their picture on one sensor.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
