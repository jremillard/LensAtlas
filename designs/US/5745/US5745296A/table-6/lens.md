# Lens of a direct imagesetter, 25 times smaller, example 3

- lens: US5745296A/table-6
- source: US5745296A
- example: Table 6 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 133.04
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
| 1 | 133.04 | 17.25 | 360.48 | 18.44416 |
| 2 | 133.04 | 100 | 360.48 | 18.31507 |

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
| 8 | -65.656 | 29.9 | air |  |
| 9 | 153.719 | 2 | 1.50347 / 81.6 | element 5 |
| 10 | 19.757 | 6.5 | air |  |
| 11 | 53.471 | 3.5 | 1.71354 / 31.1 | element 6 |
| 12 | -81.213 | 6.13 | air |  |
| 13 | 9.775 | 5.3 | 1.50347 / 81.6 | element 7 |
| 14 | 85.243 | 0.47 | air |  |
| 15 | 32.114 | 1.2 | 1.66888 / 33.8 | element 8 |
| 16 | 8.707 | 5 | air |  |
| 17 | infinity | 4 | air | stop |
| 18 | -5.561 | 1.2 | 1.66888 / 33.8 | element 9 |
| 19 | -31.156 | 4 | 1.50347 / 81.6 | element 10 |
| 20 | -9.07 | 0.25 | air |  |
| 21 | -19.045 | 4 | 1.4948 / 70.2 | element 11 |
| 22 | -12.344 | 0.2 | air |  |
| 23 | 71.003 | 3.5 | 1.4948 / 70.2 | element 12 |
| 24 | -109.05 | 0.1 | air |  |
| 25 | 34.908 | 3.5 | 1.4948 / 70.2 | element 13 |
| 26 | -60.862 | 0.1 | air |  |
| 27 | 28.05 | 3 | 1.4948 / 70.2 | element 14 |
| 28 | 93.255 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 133.04 | mm | 0.532 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 133.04 | mm | 0.532 | printed | Table 6 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 18.44 | mm | 0.02 | printed | example 3 in text.md |
| magnification_1 | magnification | position 1 | -0.04 |  | 0.0006 | printed | example 3 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 18.31 | mm | 0.02 | printed | example 3 in text.md |
| magnification_2 | magnification | position 2 | -0.039 |  | 0.0006 | printed | example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed F-number 2.5 is for an infinitely distant object.
- Position 2: diodes 100 mm in front of the first lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the Abbe number of surface 13 is 81.6, not 31.6. The patent prints 31.6.
  The other lenses of this patent print 81.6 for the same index. The focus for blue and red light
  (486 and 656 nm) then differs by 0.38 % of the focal length instead of 0.82 %.
