# Zoom lens, 20 elements, 28.87 to 72.65 mm, f/2.91

- lens: US7075731B1/embodiment
- source: US7075731B1
- example: The lens table in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.87 to 72.65
- f_number: 2.91
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Large aperture zoom lens". It has 20 elements and 4
aspheric surfaces. The focal length is 28.87 to 72.65 mm at f/2.91. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d16 | d25 | d35 |
|---|---|---|---|---|---|---|
| 1 | 28.87 | 2.91 | 2.694 | 9.782 | 6.786 | 39.09476 |
| 2 | 49.98 | 2.91 | 16.985 | 3.828 | 2.409 | 52.94111 |
| 3 | 72.65 | 2.91 | 27.814 | 0.985 | 0.997 | 61.21042 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 333.1075 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 77.6323 | 1 | air |  |
| 3 | 74.5678 | 7.5878 | 1.6968 / 55.5 | element 2 |
| 4 | -899.7118 | 0.2 | air |  |
| 5 | 47.0695 | 5.5826 | 1.7725 / 49.6 | element 3 |
| 6 | 92.1616 | d6 | air |  |
| 7 | 91.4948 | 0.2 | 1.5361 / 41.2 | element 4, asphere |
| 8 | 60.7311 | 1 | 1.804 / 46.6 | element 5 |
| 9 | 15.3347 | 5.7 | air |  |
| 10 | -49.6859 | 0.8 | 1.804 / 46.6 | element 6 |
| 11 | 56.8731 | 0.1 | air |  |
| 12 | 34.3769 | 5.0582 | 1.80518 / 25.4 | element 7 |
| 13 | -70.7589 | 3.8077 | air |  |
| 14 | -17.7484 | 1 | 1.48749 / 70.2 | element 8 |
| 15 | 88.895 | 2.4 | 1.80518 / 25.4 | element 9 |
| 16 | -400.8377 | d16 | air |  |
| 17 | infinity | 0.8 | air | stop |
| 18 | 32.9501 | 4.5533 | 1.497 / 81.6 | element 10 |
| 19 | 218.9272 | 0.334 | air |  |
| 20 | 42.2568 | 0.2 | 1.5361 / 41.2 | element 11, asphere |
| 21 | 50.5518 | 4.1798 | 1.48749 / 70.2 | element 12 |
| 22 | 774.1028 | 0.2883 | air |  |
| 23 | -1096.67 | 4.9331 | 1.497 / 81.6 | element 13 |
| 24 | -36.1775 | 1 | 1.84666 / 23.8 | element 14 |
| 25 | -80.5109 | d25 | air |  |
| 26 | 57.8584 | 3.3516 | 1.48749 / 70.2 | element 15 |
| 27 | 851.4063 | 0.11 | air |  |
| 28 | 37.524 | 8.2312 | 1.497 / 81.6 | element 16 |
| 29 | -46.1404 | 4.8987 | air |  |
| 30 | -40.8554 | 1 | 1.834 / 37.2 | element 17 |
| 31 | 34.9959 | 0.2 | 1.5361 / 41.2 | element 18 |
| 32 | 39.0704 | 0.2 | air | asphere |
| 33 | 34.4669 | 5.8463 | 1.58144 / 40.8 | element 19 |
| 34 | -77.0642 | 0.2 | 1.5361 / 41.2 | element 20 |
| 35 | -56.7993 | d35 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 1.7698 | 1.51609E-05 | -2.40934E-09 | -3.815E-11 | 3.90581E-13 |
| 20 | -0.3805 | -1.01321E-05 | 2.64212E-10 | -9.59136E-12 | -5.6031E-14 |
| 32 | -6.2476 | 2.39974E-05 | -2.88771E-08 | -1.11697E-10 | 1.02647E-12 |
| 35 | 12.8865 | 2.35429E-05 | 4.67954E-08 | 1.1988E-10 | -1.40158E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.87 | mm | 0.115 | printed | The lens table in text.md |
| f_2 | focal length | position 2 | 49.98 | mm | 0.2 | printed | The lens table in text.md |
| f_3 | focal length | position 3 | 72.65 | mm | 0.291 | printed | The lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 30 is printed as 40.8554; the minus sign is lost: with -40.8554 all three
  focal lengths fit within 0.01 % and the focal length of the last group is the printed 0.75 of
  72.65 mm.
- Two Abbe numbers are printed with a 1 too many (146.6 at surface 8 and 141.2 at surface 34): 46.6
  and 41.2 are the values of the same glasses at the other surfaces.
- A10 of surface 35 is taken as -1.40158 x 10^-13, although only one sign is printed: with the
  positive sign light on the axis misses the focus by up to 1.2 mm, with the negative one it comes
  together (0.05 mm).
- The equation signs of the aspheric terms are printed as minus signs: "A6--2.40934" means A6 =
  -2.40934.
- The table was read by an AI from the text of the patent and traced before it was taken.
