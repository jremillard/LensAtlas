# Phone camera lens of three aspheric lenses with the stop in front, 3.88 mm, f/2.49, example 7

- lens: US6970306B2/example-7
- source: US6970306B2
- example: Example 7 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.49
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Seiko Epson Corporation from the patent "Imaging lens". It has 4 elements and
4 aspheric surfaces. The focal length is 3.88 mm at f/2.49, with a half field of 32.5 degrees.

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
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.298 | air | stop |
| 2 | 2.084 | 1.576 | 1.499 / 81.6 | element 1 |
| 3 | -5.581 | 0.44 | air |  |
| 4 | -0.996 | 0.8 | 1.653 / 33.8 | element 2, asphere |
| 5 | -1.629 | 0.1 | air | asphere |
| 6 | 1.949 | 1.25 | 1.533 / 55.3 | element 3, asphere |
| 7 | 2.224 | 0.551 | air | asphere |
| 8 | infinity | 0.55 | 1.5168 / 64.2 | element 4 |
| 9 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -2.922 | -7.1558E-02 | 5.1636E-02 | -4.9006E-03 | -2.7308E-03 |
| 5 | -1.603 | 1.1023E-02 | 8.1925E-03 | 3.2431E-03 | 0 |
| 6 | -5.436 | -1.4588E-02 | -1.9811E-03 | 9.0889E-05 | 0 |
| 7 | -5.301 | -1.2391E-02 | -1.3507E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | Example 7 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.1 | printed | Example 7 in text.md |
| f1 | focal length of lens 1 | surfaces 2 and 3 alone | 3.27 | mm | 0.0327 | printed | table 7 in text.md |
| f2 | focal length of lens 2 | surfaces 4 and 5 alone | -7.83 | mm | 0.0783 | printed | table 7 in text.md |
| f3 | focal length of lens 3 | surfaces 6 and 7 alone | 11.45 | mm | 0.1145 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The flat plate in front of the sensor is given as "glass" without numbers; 1.5168 / 64.2 (BK7) is
  used here.
- The paraxial image lies 0.491 mm behind the plate, the printed distance 0.5 mm is that of the
  sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
