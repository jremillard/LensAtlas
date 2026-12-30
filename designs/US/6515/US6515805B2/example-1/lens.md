# Zoom lens, 4 elements, 2 to 3.7 mm, f/3.09 to 4.18

- lens: US6515805B2/example-1
- source: US6515805B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2 to 3.7
- f_number: 3.09 to 4.18
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 4 elements and 4
aspheric surfaces. The focal length is 2 to 3.7 mm at f/3.09 to 4.18. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 2 | 3.09 | 3.703 | 0.4 | 0.320686 |
| 2 | 2.8 | 3.64 | 1.996 | 0.947 | 0.3239379 |
| 3 | 3.7 | 4.18 | 1.114 | 1.505 | 0.3044917 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -169.079 | 0.924 | 1.522 / 52.2 | element 1, asphere |
| 2 | 2.2 | d2 | air | asphere |
| 3 | 2.074 | 1.6 | 1.8042 / 46.5 | element 2, asphere |
| 4 | 7.532 | 1.45 | 1.58463 / 60.65 | element 3 |
| 5 | -10.154 | 0.2 | air | asphere |
| 6 | infinity | d6 | air | stop |
| 7 | infinity | 1.7 | 1.5168 / 64.2 | element 4 |
| 8 | infinity | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.5773E-03 | -2.1267E-03 | 2.9253E-04 | -2.4603E-05 |
| 2 | 0 | 4.1716E-04 | 3.8291E-03 | -2.6764E-03 | 0 |
| 3 | 0 | -6.3784E-03 | -1.4167E-03 | -4.2493E-03 | 3.198E-03 |
| 5 | 0 | 3.0068E-02 | 3.2197E-01 | -8.4844E-01 | 7.1957E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2 | mm | 0.008 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 2.8 | mm | 0.0112 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 3.7 | mm | 0.0148 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 1.9567), `f_2`
  (calculated 2.841). The printed focal lengths are rounded to two digits.
- The third value of d2 is printed as 4.114 and was read as 1.114: only then do the focal length and
  the place of the image of the long end agree.
- The image stays at the same place at all positions, which shows that the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
