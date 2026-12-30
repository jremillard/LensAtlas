# Zoom lens for a copying machine, 6 elements, 209.5 to 185.5 mm, f/7 to 6.4

- lens: US5600489A/embodiment-2
- source: US5600489A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 209.5 to 185.5
- f_number: 7 to 6.4
- half_field_deg: not given
- magnification: -1 to -2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a copying machine by Minolta. It makes copies from half size to double size while
the original and the copy stay where they are: the front and the rear element move against the
middle group, and the whole lens moves along. It has 6 elements with spherical surfaces only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 209.5 | 7 | not given | 413.0362 | -1 | 1.517 | 1.457 | 391.2602 |
| 2 | 185.5 | 6.4 | not given | 537.8394 | -0.5 | 13.232 | 11.947 | 244.1821 |
| 3 | 185.5 | 6.4 | not given | 257.9877 | -2 | 14 | 11 | 524.2146 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -155.19 | 3.6 | 1.5182 / 59.0 | element 1 |
| 2 | 2083.9 | d2 | air |  |
| 3 | 52.85 | 5.5 | 1.7130 / 53.9 | element 2 |
| 4 | 100.24 | 0.3 | air |  |
| 5 | 53.45 | 5 | 1.7130 / 53.9 | element 3 |
| 6 | 96.42 | 3.7 | air |  |
| 7 | 1163.05 | 3 | 1.5927 / 35.5 | element 4 |
| 8 | 37.46 | 4.6 | air |  |
| 9 | infinity | 5 | air | stop |
| 10 | 77.57 | 5.8 | 1.7495 / 50.0 | element 5 |
| 11 | -240.25 | d11 | air |  |
| 12 | 120.34 | 3.5 | 1.5407 / 47.2 | element 6 |
| 13 | 69.3 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 209.5 | mm | 0.43995 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 185.5 | mm | 0.38955 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 185.5 | mm | 0.38955 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the patent the glass of element 5 stands one line too high, in the line of the stop.
- The three positions are for magnifications of -1, -0.5 (reduction) and -2 (enlargement). The
  patent prints them but no object distance. The object distance and the last thickness are
  calculated from them. The distance from original to copy is then 847.27, 847.20 and 847.20 mm, and
  the patent says that it stays constant. This proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
