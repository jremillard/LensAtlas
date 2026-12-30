# Zoom lens, 10 elements, 39.00006 to 155.0005 mm, f/5.07 to 12.4

- lens: US6433940B1/embodiment-7
- source: US6433940B1
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.00006 to 155.0005
- f_number: 5.07 to 12.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 10 elements
and 2 aspheric surfaces. The focal length is 39.00006 to 155.0005 mm at f/5.07 to 12.4. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d11 | d18 |
|---|---|---|---|---|---|
| 1 | 39.00006 | 5.07 | 2.39713 | 12.68411 | 8.50003 |
| 2 | 78.00015 | 7.93 | 13.38809 | 6.32098 | 28.17824 |
| 3 | 155.0005 | 12.4 | 17.71289 | 2.5 | 68.63072 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -41.7856 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | -71.0649 | 0.2 | air |  |
| 3 | 27.0469 | 3.0355 | 1.497 / 81.54 | element 2 |
| 4 | -100.2 | d4 | air |  |
| 5 | -19.5893 | 1.2226 | 1.834 / 37.16 | element 3 |
| 6 | 10.2509 | 3.8546 | 1.74077 / 27.79 | element 4 |
| 7 | -34.7172 | 0.5546 | air |  |
| 8 | infinity | 3.7692 | air | stop |
| 9 | 17.773 | 2.3607 | 1.80809 / 22.76 | element 5 |
| 10 | 11.2606 | 4.4446 | 1.48749 / 70.23 | element 6 |
| 11 | -15.4109 | d11 | air | asphere |
| 12 | -46.7644 | 0.25 | 1.52288 / 52.5 | element 7, asphere |
| 13 | -84.1095 | 1 | 1.804 / 46.57 | element 8 |
| 14 | 74.4998 | 0.2 | air |  |
| 15 | 43.7443 | 2.7938 | 1.80809 / 22.76 | element 9 |
| 16 | -280.1664 | 4.771 | air |  |
| 17 | -12.8051 | 1.5 | 1.72916 / 54.68 | element 10 |
| 18 | -152.0771 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.608 | 2.6727E-05 | -2.0459E-07 | 4.8924E-09 | -1.7009E-10 |
| 12 | -3.9144 | 5.621E-05 | 1.9143E-07 | -1.557E-09 | 1.8313E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.00006 | mm | 0.156 | printed | Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.50003 | mm | 0.23400036 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 78.00015 | mm | 0.312 | printed | Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 28.17824 | mm | 0.4680009 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 155.0005 | mm | 0.62 | printed | Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 68.63072 | mm | 0.930003 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 12 is printed as 46.7644. It is taken as -46.7644: only so do all three focal lengths and
  back focal lengths follow, within 0.01 %.
- The coefficient A_8 of surface 12 is printed as 1.5570e-09. It is taken as -1.5570e-09, the sign
  it has in Embodiment 6: then the picture is sharper over the whole field at every position (in the
  corner at the short focal length 0.1 mm or less instead of 0.6 mm).
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0047 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
