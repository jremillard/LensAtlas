# Wide angle telecentric projection lens, 6 elements, 53.3 mm, f/8

- lens: US4189211A/table-1
- source: US4189211A
- example: Table I
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 53.3
- f_number: 8
- half_field_deg: 24
- magnification: -1/48
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for a liquid crystal light valve, by Kollmorgen, with a long prism block between
lens and picture. The light leaves the picture in parallel pencils (telecentric). The table runs
from the screen to the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 2470.4 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.07 | 10 | 1.6031 / 65.41 | element 1 |
| 2 | 37.06 | 12 | 1.68893 / 31.18 | element 2 |
| 3 | 59.76 | 73.86 | air |  |
| 4 | infinity | 25.54 | air | stop |
| 5 | -23.53 | 10.6 | 1.68893 / 31.18 | element 3 |
| 6 | -211.36 | 1.11 | air |  |
| 7 | -85.05 | 8.5 | 1.62014 / 63.52 | element 4 |
| 8 | -32.75 | 0.5 | air |  |
| 9 | 346.78 | 11.8 | 1.62014 / 63.52 | element 5 |
| 10 | -66.97 | 0.5 | air |  |
| 11 | 119.38 | 9.9 | 1.52054 / 69.71 | element 6 |
| 12 | -228.92 | 5 | air |  |
| 13 | infinity | 100 | 1.45846 / 67.83 | prism |
| 14 | infinity | 4.93 | air |  |
| 15 | infinity | 12.5 | 1.45846 / 67.83 | cover plate |
| 16 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 53.3 | mm | 0.22 | printed | text after table I |
| magnification | magnification |  | -0.0208333333 |  | 0.0003 | printed | text after table I: nominal magnification 48 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With the printed distances the image falls close to the last surface of the cover plate, where the
  patent puts the object. The printed distance there is 0.
- F-number: the patent calls 8.0 the finite F-number of the system. It is taken here as focal length
  divided by pupil; the difference is 2 % at this magnification.
- Field: a field of view of 48 degrees is printed, for an object 45 mm in diameter.
- The table was read by an AI from the text of the patent and traced before it was taken.
