# Phone camera lens of three aspheric lenses with the stop in front, 3.89 mm, f/2.52, example 13

- lens: US6970306B2/example-13
- source: US6970306B2
- example: Example 13 in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 2.52
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Seiko Epson Corporation from the patent "Imaging lens". It has 4 elements and
6 aspheric surfaces. The focal length is 3.89 mm at f/2.52, with a half field of 32.5 degrees.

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
| 1 | infinity | 0.622 | air | stop |
| 2 | 2.49 | 1.381 | 1.606 / 65.5 | element 1, asphere |
| 3 | -113.237 | 0.588 | air | asphere |
| 4 | -1.452 | 0.8 | 1.935 / 20.9 | element 2, asphere |
| 5 | -2.317 | 0.1 | air | asphere |
| 6 | 1.669 | 1.2 | 1.606 / 65.5 | element 3, asphere |
| 7 | 2.168 | 0.826 | air | asphere |
| 8 | infinity | 0.55 | 1.5168 / 64.2 | element 4 |
| 9 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.24 | -4.3621E-03 | 6.3679E-04 | -5.0651E-04 | 0 |
| 3 | 0 | 2.6236E-03 | -5.392E-03 | 4.8614E-04 | 0 |
| 4 | -6.332 | -4.6225E-02 | 5.8746E-02 | -2.0659E-02 | 2.6978E-03 |
| 5 | -0.601 | 2.0408E-02 | 1.5446E-02 | -3.2338E-04 | 0 |
| 6 | -5.502 | 6.0663E-03 | -2.6301E-04 | 5.0939E-05 | 0 |
| 7 | -6.116 | -2.6399E-03 | 4.771E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | Example 13 in text.md |
| bf | paraxial focus from the last surface |  | 0.5 | mm | 0.1 | printed | Example 13 in text.md |
| f1 | focal length of lens 1 | surfaces 2 and 3 alone | 4.04 | mm | 0.0404 | printed | table 7 in text.md |
| f2 | focal length of lens 2 | surfaces 4 and 5 alone | -7.52 | mm | 0.0752 | printed | table 7 in text.md |
| f3 | focal length of lens 3 | surfaces 6 and 7 alone | 6.28 | mm | 0.0628 | printed | table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The flat plate in front of the sensor is given as "glass" without numbers; 1.5168 / 64.2 (BK7) is
  used here.
- The paraxial image lies 0.449 mm behind the plate, the printed distance 0.5 mm is that of the
  sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
