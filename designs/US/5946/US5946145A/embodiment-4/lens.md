# Zoom lens, 11 elements, 39.1404 to 185.6034 mm, f/3.88 to 11.03

- lens: US5946145A/embodiment-4
- source: US5946145A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39.1404 to 185.6034
- f_number: 3.88 to 11.03
- half_field_deg: 28.9 to 6.51
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements and 1 aspheric surface. The focal length is 39.1404 to 185.6034 mm at f/3.88 to 11.03, with
a half field of 28.9 to 6.51 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39.1404 | 3.88 | 28.9 | 1.52 | 3.1692 | 4.4308 | 20.7598 | 7.9804 |
| 2 | 76.0013 | 6.18 | 15.36 | 13.6819 | 4.2974 | 3.3026 | 11.9921 | 29.6382 |
| 3 | 126.6695 | 8.71 | 9.44 | 22.0757 | 5.3942 | 2.2058 | 7.2574 | 54.4074 |
| 4 | 185.6034 | 11.03 | 6.51 | 28.6921 | 6.3333 | 1.2667 | 4.18 | 78.3845 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.1567 | 4.307 | 1.48749 / 70.45 | element 1 |
| 2 | -39.1087 | 1.393 | 1.84666 / 23.83 | element 2 |
| 3 | -64.5503 | d3 | air |  |
| 4 | -46.5542 | 1.013 | 1.8042 / 42.97 | element 3 |
| 5 | 21.4634 | 0.887 | air |  |
| 6 | 19.8299 | 3.42 | 1.76182 / 26.55 | element 4 |
| 7 | -73.267 | d7 | air |  |
| 8 | -22.7369 | 1.013 | 1.7725 / 49.61 | element 5 |
| 9 | 436.3215 | d9 | air |  |
| 10 | infinity | 1.773 | air | stop |
| 11 | 39.1568 | 3.8 | 1.48749 / 70.45 | element 6 |
| 12 | -14.4724 | 1.013 | 1.84666 / 23.83 | element 7 |
| 13 | -25.6533 | 0.633 | air |  |
| 14 | 60.5646 | 2.533 | 1.5145 / 63.05 | element 8 |
| 15 | -24.9534 | d15 | air | asphere |
| 16 | -295.5822 | 3.42 | 1.72825 / 28.31 | element 9 |
| 17 | -27.708 | 0.76 | air |  |
| 18 | -57.5935 | 1.267 | 1.8042 / 46.51 | element 10 |
| 19 | 126.6667 | 5.827 | air |  |
| 20 | -15.445 | 1.52 | 1.8042 / 46.51 | element 11 |
| 21 | -89.3643 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | 2.48433E-05 | 4.04532E-08 | -2.85972E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1404 | mm | 0.157 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.9804 | mm | 0.2348424 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 76.0013 | mm | 0.304 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.6382 | mm | 0.4560078 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 126.6695 | mm | 0.507 | printed | Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 54.4074 | mm | 0.760017 | printed | Embodiment 4 in text.md |
| f_4 | focal length | position 4 | 185.6034 | mm | 0.742 | printed | Embodiment 4 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 78.3845 | mm | 1.1136204 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Half field: the patent prints "2 omega = 28.9 to 6.51", but these are half angles. The whole angle
  at 186 mm would give an image height of 10.6 mm. As half angles they give 20.9 to 22.0 mm at all
  positions, the half diagonal of 35 mm film, and the text names image heights up to 15 mm.
- Misprint corrected: the index of the lens between surfaces 4 and 5 is 1.8042, the patent text has
  1.83500. With it all four printed focal lengths, all four back focus values and the printed focal
  length of the second lens group, -318.41 mm, follow. The Abbe number 42.97 is kept as printed; it
  belongs to 1.835, the glass with 1.8042 has about 46.5.
- The text prints the thickness at surface 20 as "1,520". Taken as 1.520.
- The table was read by an AI from the text of the patent and traced before it was taken.
