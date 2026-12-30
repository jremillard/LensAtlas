# Lens of a direct imagesetter, 25 times smaller, example 1

- lens: US5745296A/table-1
- source: US5745296A
- example: Table 1 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 127.68 to 150.75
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
| 1 | 138.46 | 17.25 | 360.48 | 18.0039 |
| 2 | 138.46 | 100 | 360.48 | 17.87494 |
| 3 | 127.68 | 27.25 | 350.48 | 18.00155 |
| 4 | 150.75 | 7.25 | 370.48 | 18.00576 |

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
| 8 | -65.656 | 35.3 | air |  |
| 9 | 93.72 | 2 | 1.50347 / 81.6 | element 5 |
| 10 | 20.79 | 6.5 | air |  |
| 11 | 31.514 | 3.5 | 1.71354 / 31.1 | element 6 |
| 12 | -2824.027 | 0.35 | air |  |
| 13 | 10 | 5.3 | 1.50347 / 81.6 | element 7 |
| 14 | 35.19 | 0.7 | air |  |
| 15 | 20.874 | 1.2 | 1.66888 / 33.8 | element 8 |
| 16 | 7.4 | 5.15 | air |  |
| 17 | infinity | 4.09 | air | stop |
| 18 | -5.748 | 1.2 | 1.66888 / 33.8 | element 9 |
| 19 | -25.828 | 4 | 1.50347 / 81.6 | element 10 |
| 20 | -9.2 | 0.25 | air |  |
| 21 | -24.12 | 4 | 1.50347 / 81.6 | element 11 |
| 22 | -12.8 | 0.2 | air |  |
| 23 | 59.8 | 3.5 | 1.50347 / 81.6 | element 12 |
| 24 | -49.4 | 0.1 | air |  |
| 25 | 40.04 | 3.5 | 1.50347 / 81.6 | element 13 |
| 26 | -131.719 | 0.1 | air |  |
| 27 | 50 | 3 | 1.50347 / 81.6 | element 14 |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 138.46 | mm | 0.554 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 138.46 | mm | 0.554 | printed | Table 1 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 18 | mm | 0.02 | printed | example 1 in text.md |
| magnification_1 | magnification | position 1 | -0.04 |  | 0.0006 | printed | example 1 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 17.87 | mm | 0.02 | printed | example 1 in text.md |
| magnification_2 | magnification | position 2 | -0.039 |  | 0.0006 | printed | example 1 in text.md |
| magnification_3 | magnification | position 3 | -0.0405 |  | 0.0003 | printed | Table 2 in text.md |
| magnification_4 | magnification | position 4 | -0.0395 |  | 0.0003 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed F-number 2.5 is for an infinitely distant object.
- The table prints 5.80 for the thickness of surface 13. With 5.30, as in the other two examples,
  the printed focal length (138.46), back focus (18.00) and magnification follow; with 5.80 they
  come out as 145.4 and 17.47.
- Positions 3 and 4: the first lens moves by 10 mm to change the size (Table 2).
- Position 2: diodes 100 mm in front of the first lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
