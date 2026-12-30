# Wide-angle lens, 6 elements, 2.75 mm, f/2.2

- lens: US12674967B1/example-2
- source: US12674967B1
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.75
- f_number: 2.2
- half_field_deg: 86
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by an independent inventor from a patent on compact wide-angle lenses. It has 6
elements and 7 aspheric surfaces. The focal length is 2.75 mm at f/2.2, with a half field of 86
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7107765 | 1.496998 / 81.594687 | element 1 |
| 2 | 2.326901 | 2.067821 | air |  |
| 3 | -7.441064 | 2.54835 | 1.634086 / 23.177698 | element 2, asphere |
| 4 | -5.751266 | 0.2185 | air | asphere |
| 5 | 13.07275 | 1.53735 | 1.592824 / 68.624378 | element 3 |
| 6 | -4.07746 | 0.7685 | air |  |
| 7 | 28.56112 | 0.6804513 | 1.634086 / 23.177698 | element 4, asphere |
| 8 | 2.391581 | 3.314497 | 1.536497 / 55.980688 | element 5, asphere |
| 9 | -4.604154 | 0.1647 | air | asphere |
| 10 | 5.840158 | 1.124511 | 1.634086 / 23.177698 | element 6, asphere |
| 11 | 3.746398 | 0.4672647 | air | asphere |
| 12 | infinity | 0.4742125 | 1.516797 / 64.212351 | filter |
| 13 | infinity | 1.361274 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.475855E-03 | 1.63831E-04 | 0 |
| 4 | 0 | 4.223131E-03 | 3.7288E-04 | 0 |
| 7 | 0 | 1.391169E-03 | -1.20858E-04 | -3.51E-06 |
| 8 | -0.8985313 | 0 | 0 | 0 |
| 9 | 0 | -2.45971E-04 | 4.22076E-04 | -3.11E-05 |
| 10 | 0 | -1.5685364E-02 | 2.94196E-04 | -2.09E-05 |
| 11 | 0 | -1.891182E-02 | 4.1898E-04 | -9.55E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.75 | mm | 0.013 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed focal lengths of the groups: front -8.38, middle 4.66, cemented pair 9.87, rear -20.69 mm.
  Image circle 6.24 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
