# Projection lens for a three-chip mirror projector, 40 mm, f/2.5

- lens: US10663840B2/example
- source: US10663840B2
- example: Tables 1 and 2 in text.md
- type: projection lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40.0
- f_number: 2.5
- half_field_deg: 21.2
- wavelength_um: 0.5876
- reading: AI

## Description

Long projection lens with 19 single and air-spaced lenses for a projector with three mirror chips
and a prism unit with an oblique air gap. By Konica Minolta, Inc., from the patent "Projection-type
display device".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 15.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200.548 | 8.998 | 1.5168 / 64.2 | element 1 |
| 2 | -339.167 | 0.44 | air |  |
| 3 | 144.309 | 4.397 | 1.58913 / 61.3 | element 2 |
| 4 | 63.164 | 9.887 | air |  |
| 5 | 338.864 | 3.517 | 1.497 / 81.6 | element 3 |
| 6 | 83.834 | 13.026 | air |  |
| 7 | -71.547 | 3.517 | 1.6727 / 32.2 | element 4 |
| 8 | 217.426 | 13.262 | air |  |
| 9 | 320.664 | 8.512 | 1.5168 / 64.2 | element 5 |
| 10 | -84.918 | 33.543 | air |  |
| 11 | -465.975 | 6.155 | 1.72342 / 38 | element 6 |
| 12 | -124.991 | 0.44 | air |  |
| 13 | 70.81 | 7.314 | 1.63854 / 55.4 | element 7 |
| 14 | infinity | 4.246 | air |  |
| 15 | -111.617 | 2.638 | 1.497 / 81.6 | element 8 |
| 16 | 72.389 | 4.07 | air |  |
| 17 | 197.279 | 2.198 | 1.497 / 81.6 | element 9 |
| 18 | 56.031 | 6.964 | air |  |
| 19 | -66.585 | 2.198 | 1.497 / 81.6 | element 10 |
| 20 | 4279.727 | 22.746 | air |  |
| 21 | 234.753 | 6.155 | 1.68893 / 31.2 | element 11 |
| 22 | -113.689 | 0.44 | air |  |
| 23 | infinity | 51.874 | air | stop |
| 24 | -225.015 | 7.195 | 1.497 / 81.6 | element 12 |
| 25 | -45.823 | 3.23 | air |  |
| 26 | -42.827 | 2.638 | 1.7859 / 43.9 | element 13 |
| 27 | infinity | 0.925 | air |  |
| 28 | 249.857 | 8.839 | 1.497 / 81.6 | element 14 |
| 29 | -68.63 | 0.44 | air |  |
| 30 | 130.099 | 8.062 | 1.497 / 81.6 | element 15 |
| 31 | -137.475 | 21.003 | air |  |
| 32 | -1674.608 | 3.517 | 1.7859 / 43.9 | element 16 |
| 33 | 63.477 | 3.208 | air |  |
| 34 | 72.886 | 9.565 | 1.497 / 81.6 | element 17 |
| 35 | -186.634 | 3.48 | air |  |
| 36 | 138.054 | 5.116 | 1.497 / 81.6 | element 18 |
| 37 | infinity | 0.44 | air |  |
| 38 | 152.648 | 4.779 | 1.497 / 81.6 | element 19 |
| 39 | infinity | 9.552 | air |  |
| 40 | infinity | 17 | 1.5168 / 64.2 | prism 1, rear half, element 20 |
| 41 | infinity | 0.01 | air |  |
| 42 | infinity | 17 | 1.5168 / 64.2 | prism 1, front half, element 21 |
| 43 | infinity | 1 | air |  |
| 44 | infinity | 71 | 1.5168 / 64.2 | color prism, element 22 |
| 45 | infinity | 4.397 | air |  |
| 46 | infinity | 2.638 | 1.50847 / 61.2 | cover glass, element 23 |
| 47 | infinity | 0.519 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 40 | mm | 0.12 | printed | Tables 1 and 2 in text.md |
| image | distance of the image from the last surface | object at infinity | 0.519 | mm | 0.03 | printed | Tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The air gap of 0.010 mm inside the first prism is tilted by 33 degrees. It is entered straight, so
  the coma that it makes is missing.
- The point of the patent: moving element 18 by -0.8 mm across the axis (downward), or turning it by
  -0.2 degrees, or turning element 9 by -0.1 degrees, makes good that coma. The table is the lens
  without these shifts.
- The table was read by an AI from the text of the patent and traced before it was taken.
