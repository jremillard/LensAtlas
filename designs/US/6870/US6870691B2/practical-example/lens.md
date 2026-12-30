# Zoom lens with a shutter apart from the stop, digital camera, 1 to 2.86, f/2.6

- lens: US6870691B2/practical-example
- source: US6870691B2
- example: Practical Example, table 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 0.99457 to 2.86
- f_number: 2.6 to 5.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Image taking apparatus". It has 11 elements and 6
aspheric surfaces. The focal length is 0.99457 to 2.86 mm at f/2.6 to 5.1. The table gives 6
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.71.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d7 | d14 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | infinity | 2.6 | 3.183 | 0.539 | 1.837 | -0.001314298 |
| 2 | 1.75 | infinity | 3.8 | 1.543 | 3.213 | 0.802 | -4.48941e-05 |
| 3 | 2.86 | infinity | 5.1 | 0.119 | 5.203 | 0.237 | 0.004212159 |
| 4 | 0.99457 | 35.578 | not given | 3.183 | 0.493 | 1.883 | -0.001637497 |
| 5 | 1.6923 | 35.578 | not given | 1.543 | 2.98 | 1.035 | -0.001683034 |
| 6 | 2.5444 | 35.578 | not given | 0.119 | 4.444 | 0.996 | -0.00136639 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.437 | 0.237 | 1.7725 / 49.77 | element 1, asphere |
| 2 | 1.45 | 0.522 | air | asphere |
| 3 | infinity | 1.494 | 1.84666 / 23.82 | element 2 |
| 4 | infinity | 0.368 | air |  |
| 5 | -2.299 | 0.19 | 1.7545 / 51.57 | element 3 |
| 6 | 2.255 | 0.524 | 1.83649 / 41.22 | element 4 |
| 7 | -2.783 | d7 | air |  |
| 8 | infinity | 0.024 | air | stop |
| 9 | 1.66 | 0.324 | 1.522 / 52.2 | element 5, asphere |
| 10 | 28.521 | 0.48 | air | asphere |
| 11 | 11.947 | 0.19 | 1.84937 / 35.51 | element 6 |
| 12 | 1.301 | 0.497 | 1.48749 / 70.44 | element 7 |
| 13 | -2.45 | 0.1 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | -1.705 | 0.19 | 1.84666 / 23.82 | element 8 |
| 16 | -2.363 | 0.024 | air |  |
| 17 | 8.346 | 0.402 | 1.522 / 52.2 | element 9, asphere |
| 18 | -2.413 | d18 | air | asphere |
| 19 | infinity | 0.356 | 1.5168 / 64.2 | element 10 |
| 20 | infinity | 0.119 | air |  |
| 21 | infinity | 0.142 | 1.5168 / 64.2 | element 11 |
| 22 | infinity | 0.119 | air |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.018E-01 | -5.144E-02 | 2.054E-02 | -3.549E-03 |
| 2 | 0 | 1.096E-01 | -1.567E-03 | -2.116E-02 | 3.252E-02 |
| 9 | 0 | -2.208E-02 | 2.277E-02 | -5.647E-02 | -3.952E-02 |
| 10 | 0 | -1.588E-03 | 3.355E-02 | -9.916E-02 | -4.677E-03 |
| 17 | 0 | -8.225E-03 | -1.018E-03 | 2.186E-03 | 2.652E-02 |
| 18 | 0 | -2.59E-04 | -5.065E-03 | 7.609E-03 | 2.432E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Practical Example, table 1 in text.md |
| f_2 | focal length | position 2 | 1.75 | mm | 0.007 | printed | Practical Example, table 1 in text.md |
| f_3 | focal length | position 3 | 2.86 | mm | 0.0114 | printed | Practical Example, table 1 in text.md |
| image_1 | image distance | from the last surface | 0 |  | 0.01 | printed | table 1 in text.md |
| image_2 | image distance | from the last surface | 0 |  | 0.01 | printed | table 1 in text.md |
| image_3 | image distance | from the last surface | 0 |  | 0.01 | printed | table 1 in text.md |
| image_4 | image distance | from the last surface | 0 |  | 0.01 | printed | table 1 in text.md |
| image_5 | image distance | from the last surface | 0 |  | 0.01 | printed | table 1 in text.md |
| image_6 | image distance | from the last surface | 0 |  | 0.01 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a focal length of 1 at the wide position.
- Positions 1 to 3 are for a distant object, 4 to 6 for an object at 35.578 from surface 1.
- Surface 14 is the shutter. It stands still while the stop (surface 8) moves with the lens group.
- The table was read by an AI from the text of the patent and traced before it was taken.
