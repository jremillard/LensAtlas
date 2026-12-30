# Zoom lens for reproduction, magnification -0.1890 to -0.3780

- lens: US5764426A/embodiment-1
- source: US5764426A
- example: First Embodiment in text.md
- type: reproduction zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 42.298 to 65.315
- f_number: 3.83 to 4.72
- magnification: -0.1890 to -0.3780
- wavelength_um: 0.5461
- reading: AI

## Description

A reproduction zoom lens by Nikon Corporation from the patent "Variable focal length optical
system". It has 9 elements with spherical surfaces only. The focal length is 42.298 to 65.315 mm at
f/3.83 to 4.72. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 20.42.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | magnification | object distance | F-number | d2 | d6 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 42.298 | -0.189 | 2 | 3.83 | 232.9812 | 28.895 | 17.9788 | 1.199622 |
| 2 | 51.874 | -0.25 | 2 | 4.2 | 237.8757 | 14.705 | 27.2733 | 1.199495 |
| 3 | 65.315 | -0.378 | 2 | 4.72 | 232.9918 | 1.806 | 45.0522 | 1.200409 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.52428 / 58.8 | plate glass |
| 2 | infinity | d2 | air |  |
| 3 | -267.8331 | 1.2 | 1.77651 / 49.45 | element 1 |
| 4 | 31.1151 | 4.4 | air |  |
| 5 | 37.1492 | 3.4 | 1.67765 / 32.17 | element 2 |
| 6 | 175.9009 | d6 | air |  |
| 7 | 40.8315 | 2.5 | 1.84503 / 43.35 | element 3 |
| 8 | -91.0419 | 0.1 | air |  |
| 9 | 22.7155 | 4.2 | 1.49926 / 82.52 | element 4 |
| 10 | -45.9596 | 1.2 | 1.80945 / 33.89 | element 5 |
| 11 | 34.2655 | 1 | air |  |
| 12 | infinity | 5.35 | air | stop |
| 13 | 28.6194 | 1.2 | 1.75455 / 35.19 | element 6 |
| 14 | 18.2542 | 13.5 | air |  |
| 15 | 223.7545 | 3.4 | 1.62287 / 60.14 | element 7 |
| 16 | -36.3454 | 15 | air |  |
| 17 | -22.6389 | 3 | 1.58482 / 40.76 | element 8 |
| 18 | -20.1673 | 2.5 | air |  |
| 19 | -23.0902 | 1.2 | 1.48914 / 70.41 | element 9 |
| 20 | -165.6851 | d20 | air |  |
| 21 | infinity | 0.8 | 1.52428 / 58.8 | plate glass |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.189 |  | 0.001 | printed | First Embodiment in text.md |
| image_1 | image distance from the last surface | position 1 | 1.2 | mm | 0.01 | printed | First Embodiment in text.md |
| magnification_2 | magnification | position 2 | -0.25 |  | 0.001 | printed | First Embodiment in text.md |
| image_2 | image distance from the last surface | position 2 | 1.2 | mm | 0.01 | printed | First Embodiment in text.md |
| magnification_3 | magnification | position 3 | -0.378 |  | 0.001 | printed | First Embodiment in text.md |
| image_3 | image distance from the last surface | position 3 | 1.2 | mm | 0.01 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is 2 mm in front of a fixed glass plate 3 mm thick. The object heights are -107.31,
  -78.80 and -51.15 mm and the image height is 20.42 mm. The printed F-number is that of the lens at
  infinity; the effective F-numbers are 4.46, 5.26 and 6.78.
- The head of the table prints -0.1790 for the first magnification, the table of the spaces -0.1890.
  The trace gives -0.1890.
- The table was read by an AI from the text of the patent and traced before it was taken.
