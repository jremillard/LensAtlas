# Super wide angle camera lens, 7 elements, f/1.3

- lens: US5861999A/embodiment-1
- source: US5861999A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.3
- half_field_deg: 58.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Seimitsu Kabushiki Kaisha from the patent "Super wide angel lens system using
an aspherical lens". It has 7 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.3,
with a half field of 58.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- All lengths are given for a focal length of 1.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.361 | 0.634 | 1.7725 / 49.6 | element 1 |
| 2 | 2.917 | 1.94 | air |  |
| 3 | -7.296 | 1.76 | 1.49176 / 57.4 | element 2, asphere |
| 4 | 3.887 | 2.204 | air | asphere |
| 5 | -15.84 | 1.436 | 1.84666 / 23.8 | element 3 |
| 6 | -3.45 | 0.574 | air |  |
| 7 | infinity | 1.338 | air | stop |
| 8 | -29.92 | 0.317 | 1.84666 / 23.8 | element 4 |
| 9 | 2.549 | 2.165 | 1.51633 / 64.1 | element 5 |
| 10 | -3.963 | 0.035 | air |  |
| 11 | 4.186 | 0.317 | 1.84666 / 23.8 | element 6 |
| 12 | 2.4 | 1.76 | 1.7725 / 49.6 | element 7 |
| 13 | -8.712 | 0 | air |  |
| 14 | infinity | 0.422 | 1.51633 / 64.1 | plate |
| 15 | infinity | 2.423 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.15E-02 | -7.2169E-03 | 1.0529E-03 | -7.0513E-05 |
| 4 | 0 | 7.8424E-02 | -1.3731E-02 | 1.1514E-02 | -2.2907E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 2.423 | mm | 0.006 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A10 of surface 3 is printed as 0.70513 x 10^-, without the rest of the exponent. The heights of
  this surface in table 2 give -7.051 x 10^-5, taken here.
- The table was read by an AI from the text of the patent and traced before it was taken.
