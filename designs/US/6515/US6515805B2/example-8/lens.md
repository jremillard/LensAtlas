# Zoom lens, 3 elements, 2 to 5.9 mm, f/3 to 4.1

- lens: US6515805B2/example-8
- source: US6515805B2
- example: Example 8 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2 to 5.9
- f_number: 3 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 3 elements and 4
aspheric surfaces. The focal length is 2 to 5.9 mm at f/3 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d5 | d7 |
|---|---|---|---|---|---|
| 1 | 2 | 3 | 10.798 | 1.555 | 0.2988001 |
| 2 | 4.1 | 3.6 | 3.063 | 2.553 | 0.2986182 |
| 3 | 5.9 | 4.1 | 0.7 | 3.431 | 0.2984549 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.035 | 1 | 1.522 / 52.2 | element 1, asphere |
| 2 | 8.151 | d2 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 2.08 | 3.748 | 1.51728 / 69.43 | element 2, asphere |
| 5 | -34.196 | d5 | air | asphere |
| 6 | infinity | 1 | 1.5168 / 64.2 | element 3 |
| 7 | infinity | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.4973E-03 | -2.6168E-04 | 5.924E-06 | -2.9627E-08 |
| 2 | 0 | 4.1154E-03 | -2.947E-04 | -5.4518E-06 | 5.5793E-07 |
| 4 | 0 | -5.668E-03 | -4.0373E-03 | 1.2631E-03 | -3.307E-04 |
| 5 | 0 | 7.7193E-02 | -3.9785E-01 | 1.4503E+00 | -1.9088E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2 | mm | 0.008 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 4.1 | mm | 0.0164 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 5.9 | mm | 0.0236 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 2.044). The
  printed focal lengths are rounded to two digits.
- The image stays at the same place at all positions, which shows that the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
