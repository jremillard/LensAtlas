# Camera module lens, 3 elements, 4.504 mm, f/3.5

- lens: US6560043B1/example-3
- source: US6560043B1
- example: Example 3 in text.md
- type: camera module lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.504
- f_number: 3.5
- half_field_deg: 26.95
- wavelength_um: 0.5876
- reading: AI

## Description

A camera module lens by Enplas Corporation from the patent "Image pickup lens system". It has 3
elements and 4 aspheric surfaces. The focal length is 4.504 mm at f/3.5, with a half field of 26.95
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | air | aperture plate |
| 2 | -4.043 | 1.5 | 1.52 / 56 | element 1, asphere |
| 3 | -2.005 | 0.23 | air |  |
| 4 | infinity | 1.2 | air | stop |
| 5 | -1.706 | 0.8 | 1.62 / 24 | element 2, asphere |
| 6 | 24.905 | 0.08 | air |  |
| 7 | 7.066 | 2.04 | 1.52 / 56 | element 3, asphere |
| 8 | -1.761 | 5.1409 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -11.26944 | -3.986074E-02 | 2.486513E-03 | -5.354397E-03 |
| 5 | -3.825061 | -1.080441E-01 | -8.036773E-04 | 0 |
| 7 | 0 | -2.910279E-03 | -6.485261E-05 | 0 |
| 8 | -1.08231 | -7.364571E-03 | -1.041544E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.504 | mm | 0.077 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 5.1409 | mm | 0.12 | printed | Example 3 in text.md |
| f_element1 | focal length of element 1 | surfaces 2 and 3 | 6.14 | mm | 0.098 | printed | Example 3 in text.md |
| f_element2 | focal length of element 2 | surfaces 5 and 6 | -2.55 | mm | 0.041 | printed | Example 3 in text.md |
| f_element3 | focal length of element 3 | surfaces 7 and 8 | 2.95 | mm | 0.047 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with two decimals only, so calculated focal lengths differ from the
  printed ones by up to 1.6 %. The expected values have wide tolerances for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
