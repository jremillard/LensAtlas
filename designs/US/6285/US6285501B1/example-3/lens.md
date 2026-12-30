# Zoom lens, 12 elements, 7.68 to 61.1 mm, f/2.76 to 2.74

- lens: US6285501B1/example-3
- source: US6285501B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.68 to 61.1
- f_number: 2.76 to 2.74
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens having a long back focal length with
vibration reduction function". It has 12 elements and 2 aspheric surfaces. The focal length is 7.68
to 61.1 mm at f/2.76 to 2.74. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d7 | d10 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 7.68 | 2.76 | 1 | 6.5 | 27.02591 | 16.98186 | 12.37145 |
| 2 | 15.18 | 2.8 | 9.92095 | 14 | 10.60496 | 11.4941 | 17.58385 |
| 3 | 61.1 | 2.74 | 22.90002 | 8.60227 | 3.02362 | 14.13713 | 15.1039 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.4877 | 1.5 | 1.860741 | element 1 |
| 2 | 37.9615 | 8 | 1.603001 | element 2 |
| 3 | -235.8323 | 0.5 | air |  |
| 4 | 30.5625 | 5.7452 | 1.6968 | element 3 |
| 5 | 88.5963 | d5 | air |  |
| 6 | -87.2898 | 1.2 | 1.58913 | element 4, asphere |
| 7 | 8.9513 | d7 | air |  |
| 8 | -24.2898 | 1.5 | 1.723421 | element 5 |
| 9 | 10.0575 | 3.4086 | 1.860741 | element 6 |
| 10 | 70.4631 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 16.806 | 3 | 1.5168 | element 7 |
| 13 | -11.4954 | 0.8 | 1.744 | element 8 |
| 14 | -14.4175 | 1.2 | air |  |
| 15 | -13.1313 | 2 | 1.744 | element 9 |
| 16 | -35.8019 | d16 | air |  |
| 17 | 20.6744 | 5.9965 | 1.5168 | element 10 |
| 18 | -86.3505 | 0.1042 | air | asphere |
| 19 | 23.9343 | 4.9944 | 1.5168 | element 11 |
| 20 | -17.3273 | 2.5 | 1.860741 | element 12 |
| 21 | -92.2689 | d21 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.3249E-05 | 2.7525E-08 | -1.2317E-09 | 3.2298E-12 |
| 18 | 0 | 2.9747E-05 | -7.2779E-08 | -7.6127E-11 | 5.3172E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.68 | mm | 0.0307 | printed | Example 3, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 12.37145 | mm | 0.04608 | printed | Example 3, in text.md |
| f_2 | focal length | position 2 | 15.18 | mm | 0.0607 | printed | Example 3, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 17.58385 | mm | 0.09108 | printed | Example 3, in text.md |
| f_3 | focal length | position 3 | 61.1 | mm | 0.244 | printed | Example 3, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 15.1039 | mm | 0.3666 | printed | Example 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 21 is printed as 92.2689 mm. With -92.2689 mm all three
  printed focal lengths and image distances come out. The radius of surface 18 is printed as
  -86.3505 mm in the lens table and as -86.3605 mm in the table of the aspheric surfaces.
- The table prints no Abbe numbers. It prints the indexes at the g line (435.8 nm) in the last
  column instead, see text.md.
- The table was read by an AI from the text of the patent and traced before it was taken.
