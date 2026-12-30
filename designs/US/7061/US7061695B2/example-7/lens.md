# Camera lens, 3 elements, 5 mm, f/2.8

- lens: US7061695B2/example-7
- source: US7061695B2
- example: Table 7 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Three element optical system". It has 3
elements and 4 aspheric surfaces. The focal length is 5 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6628 | 1.159 | 1.53 / 55.9 | stop |
| 2 | 5.72 | 0.2 | air | asphere |
| 3 | infinity | 0.757 | air |  |
| 4 | -1.07837 | 0.698 | 1.59 / 30.8 | element 2, asphere |
| 5 | -1.54155 | 0.085 | air | asphere |
| 6 | 8.13254 | 1.672 | 1.53 / 55.9 | element 3 |
| 7 | 13.63016 | 1.27 | air | asphere |
| 8 | infinity | 0.4 | 1.517 / 64.2 | plate |
| 9 | infinity | 0.025 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 19.20642 | -1.0243737E-02 | -9.270858E-03 | -1.2141643E-02 | -4.7005287E-03 | 0 | 0 |
| 4 | 0 | 4.4252743E-02 | 6.8139433E-02 | 2.4501737E-02 | -5.9331288E-02 | 3.5363612E-04 | 3.5807664E-02 |
| 5 | 0 | 5.961281E-02 | 1.6783025E-02 | 1.574746E-02 | -3.0817803E-03 | -3.108184E-03 | 1.5326313E-03 |
| 7 | 0 | -1.8042455E-02 | 1.4764062E-03 | -1.763396E-04 | 7.0521326E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 0.025 | mm | 0.05 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the focal length only as "about 5 mm".
- The lens table prints the radius -13.63016 for surface 7; the list of aspheric surfaces gives the
  curvature +0.07336671. The positive sign is used: with it the light comes together at the printed
  image distance.
- Table 8 of the patent is the same lens with other vignetting stops.
- The table was read by an AI from the text of the patent and traced before it was taken.
