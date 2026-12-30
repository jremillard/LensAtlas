# Zoom lens for a small reflex camera, 36.3 to 102 mm

- lens: US4730199A/example-1
- source: US4730199A
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 36.3 to 102
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for 35 mm film. A beam splitter between its front and rear parts sends light up
to the viewfinder, in place of the moving mirror of other reflex cameras. The front part makes a
smaller first image, so the finder can be small. The rear lens enlarges it for the film.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Aperture: not given in the text. No expected value depends on it.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | d5 | d13 | d23 | d24 | d30 |
|---|---|---|---|---|---|
| 1 | 1.79 | 18.86 | 0.32 | 1.2 | 17.313 |
| 2 | 7.66 | 12.99 | 2.22 | 4 | 17.2902 |
| 3 | 13.23 | 7.42 | 4.43 | 7.2 | 17.2196 |
| 4 | 19.18 | 1.47 | 6.77 | 10.7 | 17.0833 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 231.69 | 2.25 | 1.80518/25.4 |  |
| 2 | 60.86 | 7.86 | 1.60311/60.7 |  |
| 3 | -113.75 | 0.12 | air |  |
| 4 | 33 | 4 | 1.60311/60.7 |  |
| 5 | 65 | d5 | air |  |
| 6 | 180.32 | 1.2 | 1.804/46.6 |  |
| 7 | 16.04 | 4.92 | air |  |
| 8 | -44.41 | 1.15 | 1.83481/42.7 |  |
| 9 | 66.9 | 0.23 | air |  |
| 10 | 30.47 | 4.5 | 1.80518/25.4 |  |
| 11 | -34.74 | 0.67 | air |  |
| 12 | -22.94 | 1.15 | 1.804/46.6 |  |
| 13 | -82.09 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 85 | 2.42 | 1.6516/58.6 |  |
| 16 | -103.53 | 0.1 | air |  |
| 17 | 35.62 | 2.98 | 1.72/50.2 |  |
| 18 | 189.21 | 0.1 | air |  |
| 19 | 18.15 | 7.59 | 1.54072/47.2 |  |
| 20 | -140.51 | 2.46 | 1.84665/23.9 |  |
| 21 | 14.94 | 3.22 | air |  |
| 22 | 52.19 | 2.9 | 1.59551/39.2 |  |
| 23 | -39.09 | d23 | air |  |
| 24 | infinity | d24 | air | second stop |
| 25 | infinity | 18 | 1.51633/64.1 | beam splitter for the finder |
| 26 | infinity | 2.5 | air |  |
| 27 | infinity | 4.7 | air | surface 27, its radius is missing in the table |
| 28 | -34.86 | 1.3 | 1.883/40.8 |  |
| 29 | 83.9 | 8.5 | 1.56732/42.8 |  |
| 30 | -25.81 | d30 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.3 | mm | 0.145 | printed | Example 1, in text.md: f |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 1, in text.md: f |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Example 1, in text.md: f |
| f_4 | focal length | position 4 | 102 | mm | 0.408 | printed | Example 1, in text.md: f |
| fa | focal length of the first group |  | 67.068 | mm | 0.3 | printed | Example 1, in text.md: f1 |
| fb | focal length of the second group |  | -18.82 | mm | 0.0753 | printed | Example 1, in text.md: f2 |
| fc | focal length of the third group |  | 27.341 | mm | 0.109 | printed | Example 1, in text.md: f3 |
| fd | focal length of the rear unit |  | -301.326 | mm | 1.21 | printed | Example 1, in text.md: f4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height is the half diagonal of 35 mm film, which the text names.
- Surface 27 is a flat place (a field stop) in this table: its radius is missing, and with a flat
  surface all printed focal lengths follow.
- The calculated image moves by 0.23 mm over the zoom range.
- Example 2 of the patent prints only focal lengths of thin groups.
- The table was read by an AI from the text of the patent and traced before it was taken.
