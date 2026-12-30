# Zoom lens, 10 elements, 25.1 to 99.9 mm, f/4.5 to 5.6

- lens: US6097547A/master-lens-1
- source: US6097547A
- example: Master lens ML 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.1 to 99.9
- f_number: 4.5 to 5.6
- half_field_deg: 34.575 to 9.925
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Front converter lens system using a
diffractive surface". It has 10 elements and 2 aspheric surfaces. The focal length is 25.1 to 99.9
mm at f/4.5 to 5.6, with a half field of 34.575 to 9.925 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 25.1 | 4.5 | 34.575 | 1 | 27.595 | 5.469 | 33.66 |
| 2 | 49.98 | 5.1 | 19.09 | 13.75 | 12.388 | 2.906 | 46.66 |
| 3 | 99.9 | 5.6 | 9.925 | 26.349 | 2.132 | 1 | 63.73 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.809 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 37.754 | 5.9 | 1.72916 / 54.68 | element 2 |
| 3 | 772.201 | d3 | air |  |
| 4 | infinity | 1.2 | 1.7725 / 49.6 | element 3 |
| 5 | 20.886 | 6.6 | air |  |
| 6 | -62.168 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 28.92 | 0.2 | air |  |
| 8 | 26.984 | 2.9 | 1.84666 / 23.78 | element 5 |
| 9 | -3780.748 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 35.133 | 2.2 | 1.51633 / 64.14 | element 6, asphere |
| 12 | -148.923 | 0.2 | air |  |
| 13 | 18.464 | 2.4 | 1.48749 / 70.23 | element 7 |
| 14 | 125.952 | 1.6 | air |  |
| 15 | -20.686 | 1.2 | 1.84666 / 23.78 | element 8 |
| 16 | -61.416 | d16 | air |  |
| 17 | 25.457 | 3.1 | 1.65844 / 50.88 | element 9 |
| 18 | -54.972 | 5.4 | air |  |
| 19 | 127.57 | 1.2 | 1.7725 / 49.6 | element 10, asphere |
| 20 | 25.264 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 2.9181E-05 | 1.3889E-07 | 3.1922E-10 | 1.5436E-12 |
| 19 | 0 | -7.7482E-05 | -3.2732E-07 | 2.5377E-09 | -2.143E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.1 | mm | 0.1 | printed | Master lens ML 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 33.66 | mm | 0.03 | printed | Master lens ML 1 in text.md |
| f_2 | focal length | position 2 | 49.98 | mm | 0.2 | printed | Master lens ML 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 46.66 | mm | 0.03 | printed | Master lens ML 1 in text.md |
| f_3 | focal length | position 3 | 99.9 | mm | 0.4 | printed | Master lens ML 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 63.73 | mm | 0.03 | printed | Master lens ML 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The zoom lens on which the converters of this patent are screwed.
- The table was read by an AI from the text of the patent and traced before it was taken.
