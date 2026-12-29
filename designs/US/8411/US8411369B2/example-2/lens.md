# Camera lens, 10 elements, 40 mm, f/2.8

- lens: US8411369B2/example-2
- source: US8411369B2
- example: Example 2 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 2.8
- half_field_deg: 19.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus including
imaging lens and method for manufacturing imaging lens". It has 10 elements and one aspheric
surface. The focal length is 40 mm at f/2.8, with a half field of 19.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 1.7 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.64 | 1.2 | 1.62041 / 60.29 | element 1 |
| 2 | 14.6115 | 4.088 | air |  |
| 3 | 67.4515 | 2.559 | 1.7552 / 27.51 | element 2 |
| 4 | -68.1015 | 7.094 | air |  |
| 5 | 29.5588 | 4.303 | 1.6228 / 57.03 | element 3 |
| 6 | -24.8308 | 0.174 | air |  |
| 7 | -48.5997 | 1.2 | 1.64769 / 33.8 | element 4 |
| 8 | 22.1617 | 4.75 | air |  |
| 9 | -13.943 | 1.2 | 1.64769 / 33.8 | element 5 |
| 10 | 36.8604 | 4.373 | 1.7 / 48.08 | element 6 |
| 11 | -22.4714 | 0.1 | air |  |
| 12 | 81.7598 | 3.741 | 1.62041 / 60.29 | element 7 |
| 13 | -22.1829 | 1 | air | asphere |
| 14 | -86.3137 | 1.2 | 1.58887 / 61.15 | element 8 |
| 15 | 26.6709 | 1.973 | air |  |
| 16 | -92.6459 | 1.2 | 1.59551 / 39.22 | element 9 |
| 17 | 71.2964 | 0.1 | air |  |
| 18 | 43.7866 | 4.727 | 1.744 / 44.79 | element 10 |
| 19 | -42.6411 | 42.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.6037 | 9.62328E-06 | 9.25444E-09 | 1.06569E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.16 | printed | the lens table of Example 2 |
| bf | paraxial focus from the last surface of the table |  | 42.1 | mm | 0.168 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08411369-2.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d8 = 4.75, 5.61538, 7.22576; d13 = 1, 10.95186, 21.03119.
- The site has the same lens a second time: `US08411369-2.ZMX`.
- In the patent the stop is a surface of its own. It prints both parts of the space, d1a and d1b.
