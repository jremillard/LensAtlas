# Zoom lens, 19 elements, 10.3 to 97 mm, f/4.11 to 5.82

- lens: US9709779B2/example-3
- source: US9709779B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 97
- f_number: 4.11 to 5.82
- half_field_deg: 40.21 to 4.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
device, and method for producing variable magnification". It has 19 elements and 3 aspheric
surfaces. The focal length is 10.3 to 97 mm at f/4.11 to 5.82, with a half field of 40.21 to 4.8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d17 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 4.11 | 40.21026 | 2.1 | 18.62936 | 3.5519 | 3.19885 | 14.049277 |
| 2 | 50.00015 | 5.79 | 9.21685 | 28.21026 | 3.83407 | 3.36681 | 3.38394 | 35.471915 |
| 3 | 97.00042 | 5.82 | 4.79788 | 39.06515 | 2 | 1.6 | 5.15075 | 36.13074 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.6708 | 1.6 | 2.0033 / 28.27 | element 1 |
| 2 | 38.2945 | 7.45 | 1.49782 / 82.57 | element 2 |
| 3 | -587.4003 | 0.1 | air |  |
| 4 | 40.2838 | 5.45 | 1.83481 / 42.73 | element 3 |
| 5 | 280.5337 | d5 | air |  |
| 6 | 202.2993 | 1 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 7.9721 | 5.15 | air |  |
| 8 | -9.9586 | 1 | 1.883 / 40.66 | element 5 |
| 9 | -44.8957 | 0.1 | air |  |
| 10 | 74.4947 | 3.15 | 1.80809 / 22.74 | element 6 |
| 11 | -13.5735 | 0.65 | air |  |
| 12 | -10.3252 | 1 | 1.883 / 40.66 | element 7 |
| 13 | -14.1555 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 26.4355 | 1 | 1.954 / 33.46 | element 8 |
| 16 | 14.5535 | 2.95 | 1.7 / 48.11 | element 9 |
| 17 | -46.9949 | d17 | air |  |
| 18 | 13.6121 | 3.5 | 1.49782 / 82.57 | element 10 |
| 19 | -26.0652 | 1 | 2.00069 / 25.46 | element 11 |
| 20 | -274.8099 | 2.15 | air |  |
| 21 | 1292.9454 | 1 | 1.8061 / 40.71 | element 12, asphere |
| 22 | 10.6698 | 2.15 | 1.80809 / 22.74 | element 13 |
| 23 | 23.0448 | 2.8 | air |  |
| 24 | 19.2818 | 3.45 | 1.54814 / 45.51 | element 14 |
| 25 | -13.8291 | 0.1 | air |  |
| 26 | -32.9399 | 2.85 | 1.62004 / 36.4 | element 15 |
| 27 | -8.0721 | 1 | 1.954 / 33.46 | element 16 |
| 28 | -206.7578 | 0.1 | air |  |
| 29 | 18.558 | 1 | 2.00069 / 25.46 | element 17 |
| 30 | 7.4367 | 4.2 | 1.64769 / 33.73 | element 18 |
| 31 | -21.5339 | 1.75 | air |  |
| 32 | -9.9511 | 1 | 1.7433 / 49.32 | element 19 |
| 33 | -17.6298 | d33 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 19 | 9.82146E-05 | -6.04337E-07 | 2.59138E-09 | 1.16839E-11 |
| 21 | 19 | 1.53849E-05 | 1.73734E-07 | -2.83188E-09 | 0 |
| 33 | 1.9454 | -6.43442E-05 | -1.32869E-06 | 1.61809E-08 | -4.99485E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.04944 | mm | 0.0562 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.21026 deg, position 1 | 8.19 | mm | 0.164 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 50.00015 | mm | 0.2 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.47291 | mm | 0.142 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 97.00042 | mm | 0.388 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.13193 | mm | 0.145 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
