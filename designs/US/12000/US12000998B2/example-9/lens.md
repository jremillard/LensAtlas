# Zoom lens, 16 elements, 14.4 to 23.3 mm, f/2.91

- lens: US12000998B2/example-9
- source: US12000998B2
- example: Example 9, TABLE-US-00033 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 14.4 to 23.3
- f_number: 2.91
- half_field_deg: 57.56 to 42.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Magnification-variable optical system, optical
apparatus, and method for manufacturing magnification-variable optical system". It has 16 elements
and 4 aspheric surfaces. The focal length is 14.4 to 23.3 mm at f/2.91, with a half field of 57.56
to 42.22 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 | d25 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4 | 2.91 | 57.562 | 19.8415 | 7.6288 | 1.5037 | 19.7474 |
| 2 | 16 | 2.91 | 54 | 14.9293 | 7.195 | 1.6216 | 21.9244 |
| 3 | 18 | 2.91 | 50.151 | 10.0773 | 6.5331 | 1.7924 | 24.6266 |
| 4 | 23.3 | 2.91 | 42.218 | 1.6769 | 5.0307 | 1.9194 | 32.2154 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 211.8265 | 3 | 1.58887 / 61.13 | element 1, asphere |
| 2 | 15.9992 | 11.618 | air | asphere |
| 3 | 48.6821 | 2 | 1.82098 / 42.5 | element 2 |
| 4 | 25.714 | 11.5301 | air | asphere |
| 5 | -43.5876 | 1.5 | 1.49782 / 82.57 | element 3 |
| 6 | 54.1333 | 0.5681 | air |  |
| 7 | 40.3289 | 6.6069 | 1.625844 / 34.24 | element 4 |
| 8 | -86.6 | d8 | air |  |
| 9 | infinity | 0 | air |  |
| 10 | 36.9813 | 1.1 | 1.963 / 24.11 | element 5 |
| 11 | 19.6099 | 4.3 | 1.680196 / 30.69 | element 6 |
| 12 | 1248.2429 | d12 | air |  |
| 13 | 26.0906 | 1.1 | 1.84666 / 23.8 | element 7 |
| 14 | 17.5 | 6.2 | 1.489456 / 69.86 | element 8 |
| 15 | 1516.2872 | 1.5382 | air |  |
| 16 | infinity | 2.692 | air | stop |
| 17 | -46.0077 | 1.1 | 1.95375 / 32.33 | element 9 |
| 18 | 26.5003 | 5.4 | 1.84666 / 23.8 | element 10 |
| 19 | -55.714 | 0.3744 | air |  |
| 20 | infinity | -0.3 | air |  |
| 21 | 25.7684 | 6 | 1.49782 / 82.57 | element 11 |
| 22 | -51.7236 | 0.2 | air |  |
| 23 | 53.1758 | 1.1 | 1.83481 / 42.73 | element 12 |
| 24 | 17.7067 | 5 | 1.49782 / 82.57 | element 13 |
| 25 | -115.0285 | d25 | air |  |
| 26 | 57.482 | 7 | 1.49782 / 82.57 | element 14 |
| 27 | -18.9711 | 1.1 | 1.83481 / 42.73 | element 15 |
| 28 | 69.6403 | 3.9109 | air |  |
| 29 | -41.3607 | 2 | 1.860999 / 37.1 | element 16, asphere |
| 30 | -35.5329 | d30 | air |  |
| 31 | infinity | 1.6 | 1.5168 / 64.13 |  |
| 32 | infinity | 0.9492 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.09229E-05 | -1.69852E-08 | 1.67481E-11 | -8.8657E-15 | 1.9287E-18 |
| 2 | -1 | 9.21479E-06 | 2.30867E-08 | 1.30262E-11 | -4.06315E-13 | 4.844E-16 |
| 4 | 0.3178 | 1.27593E-05 | -2.12909E-09 | 9.99165E-11 | 8.39923E-14 | 6.414E-16 |
| 29 | 0 | -1.73924E-05 | -5.17645E-08 | 1.21697E-10 | -2.2434E-12 | 2.492E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | TABLE-US-00033 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 57.562 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00033 or the text next to it |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | TABLE-US-00033 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 54.0 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00033 or the text next to it |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | TABLE-US-00033 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 50.151 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00033 or the text next to it |
| f_4 | focal length | position 4 | 23.3 | mm | 0.0932 | printed | TABLE-US-00033 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 42.218 deg, position 4 | 21.6 | mm | 0.432 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, thicknesses.
- Surface 7 thickness is printed broken as '6.60 69' and read as 6.6069.
