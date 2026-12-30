# Close-up lens, 7 elements, 36.05 mm, f/2.878

- lens: US7808726B2/example-1
- source: US7808726B2
- example: Numerical Example 1, table 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 36.05 to 28.769
- f_number: 2.878
- half_field_deg: 21.51
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for photos from infinity up to life size by Sony from the patent "Image capture lens and
image capture apparatus". It has 7 elements. The front group moves 20 mm for focusing, the last two
cemented elements stand still.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.51 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | d10 |
|---|---|---|---|
| 1 | 36.05 | infinity | 1.6 |
| 2 | 28.769 | 37.7 | 21.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.89355 | 1.117 | 1.83483 / 42.72 | element 1 |
| 2 | 14.84912 | 9.753 | air |  |
| 3 | 27.61959 | 3.6 | 1.90366 / 31.32 | element 2 |
| 4 | -56.02352 | 4.909 | air |  |
| 5 | infinity | 3.099 | air | stop |
| 6 | -26.79467 | 2 | 1.84666 / 23.78 | element 3 |
| 7 | 19.62647 | 8.104 | 1.48749 / 70.44 | element 4 |
| 8 | -19.67172 | 0.3 | air |  |
| 9 | 119.69735 | 2.8 | 1.83400 / 37.34 | element 5 |
| 10 | -43.16307 | d10 | air |  |
| 11 | 37.98243 | 2 | 1.84666 / 23.78 | element 6 |
| 12 | 109.00939 | 1.1 | 1.62004 / 36.30 | element 7 |
| 13 | 20.07396 | 39.772 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.05 | mm | 0.144 | printed | lens table of Numerical Example 1, table 1 in text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 39.76 | mm | 0.16 | printed | condition (2) of table 4 in text.md, 1.103 times the focal length |
| m | magnification | position 2 | -1 |  | 0.1 | printed | unity magnification focusing in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 7 is printed as 1.48449. With it the focal length is 36.49 mm, the first
  group is 0.753 and the back focus 1.119 times the printed focal length. With 1.48749, the usual
  glass of Abbe number 70.4, the printed 36.05 mm, 0.746 and 1.103 follow, so it is used here.
- The distance from the last surface to the image is not printed. It is the calculated focus for
  infinity and the same at both settings.
- The object distance and the focal length of position 2 are calculated for the printed space of
  21.6 mm. The patent calls this setting unity magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
