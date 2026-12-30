# Lens of a direct imagesetter, 25 times smaller, example 2

- lens: US5745296A/table-5
- source: US5745296A
- example: Table 5 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 131.58
- f_number: 2.5
- wavelength_um: 0.45
- reading: AI

## Description

The lens of a machine by Asahi (Pentax) that writes on photographic plates with 2048 blue
light-emitting diodes at once. It makes a picture of the openings in front of the diodes, 25 times
smaller. The front lens and the lenses near the plate together are nearly afocal, so that small
errors of the distance do not change the size.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 450 nm.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the last thickness is the calculated image of the object. The printed back focus is
  in the expected results.

| position | focal length | object distance | d2 | d28 |
|---|---|---|---|---|
| 1 | 131.58 | 17.25 | 360.48 | 19.66324 |
| 2 | 131.58 | 100 | 360.48 | 19.53417 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 47 | 1.52485 / 64.1 | element 1 |
| 2 | -370 | d2 | air |  |
| 3 | 198.8 | 18 | 1.4948 / 70.2 | element 2 |
| 4 | -533 | 69.4 | air |  |
| 5 | -73.562 | 5 | 1.63114 / 49.8 | element 3 |
| 6 | 81.685 | 19.92 | air |  |
| 7 | 135.029 | 9.8 | 1.4948 / 70.2 | element 4 |
| 8 | -65.656 | 28.89 | air |  |
| 9 | 189.224 | 2 | 1.50347 / 81.6 | element 5 |
| 10 | 19.82 | 6.5 | air |  |
| 11 | 45.983 | 3.5 | 1.71354 / 31.1 | element 6 |
| 12 | -112.3 | 7.32 | air |  |
| 13 | 9.797 | 5.3 | 1.50347 / 81.6 | element 7 |
| 14 | 71.564 | 0.28 | air |  |
| 15 | 24.903 | 1.2 | 1.66888 / 33.8 | element 8 |
| 16 | 8.164 | 5 | air |  |
| 17 | infinity | 4 | air | stop |
| 18 | -5.65 | 1.2 | 1.66888 / 33.8 | element 9 |
| 19 | -24.77 | 4 | 1.50347 / 81.6 | element 10 |
| 20 | -8.925 | 0.25 | air |  |
| 21 | -18.87 | 4 | 1.4948 / 70.2 | element 11 |
| 22 | -12.676 | 0.2 | air |  |
| 23 | 94.898 | 3.5 | 1.4948 / 70.2 | element 12 |
| 24 | -105.792 | 0.1 | air |  |
| 25 | 38.083 | 3.5 | 1.4948 / 70.2 | element 13 |
| 26 | -155.523 | 0.1 | air |  |
| 27 | 29.723 | 3 | 1.50347 / 81.6 | element 14 |
| 28 | -211.054 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 131.58 | mm | 0.526 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 131.58 | mm | 0.526 | printed | Table 5 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 19.66 | mm | 0.02 | printed | example 2 in text.md |
| magnification_1 | magnification | position 1 | -0.04 |  | 0.0006 | printed | example 2 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 19.53 | mm | 0.02 | printed | example 2 in text.md |
| magnification_2 | magnification | position 2 | -0.039 |  | 0.0006 | printed | example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed F-number 2.5 is for an infinitely distant object.
- Position 2: diodes 100 mm in front of the first lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
