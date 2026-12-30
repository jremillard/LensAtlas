# Objective for a stereo laparoscope, visible and near infrared, 10 elements, 1.44 mm, f/2.219

- lens: US10359618B2/table-1
- source: US10359618B2
- example: Table 1A, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.44
- f_number: 2.219
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for a stereo laparoscope, visible and near infrared by Nikon from the patent
"Multispectral stereoscopic endoscope system and use of same". It has 10 elements with 4 aspheric
surfaces. The focal length is 1.44 mm at f/2.219, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 49.8949 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.0634 | 0.4838 | 1.755 / 52.30 |  |
| 2 | 1.2729307 | 0.8228 | air | asphere |
| 3 | -8.3100631 | 1.8347 | 1.84666 / 23.78 | asphere |
| 4 | -4.1293 | 0.3992 | 1.456 / 90.90 |  |
| 5 | 2.8416 | 0.3819 | air |  |
| 6 | infinity | 0.1498 | air | stop |
| 7 | 2.5557 | 1.5536 | 1.52855 / 76.98 |  |
| 8 | -1.4512 | 0.3992 | 1.64049 / 60.10 |  |
| 9 | -3.065 | 0.1468 | air |  |
| 10 | 3.0872 | 1.8073 | 1.456 / 90.90 |  |
| 11 | -1.8957 | 0.3992 | 1.65412 / 39.70 |  |
| 12 | 3.9052801 | 0.1497 | air | asphere |
| 13 | 2.1566 | 1.9418 | 1.52855 / 76.98 |  |
| 14 | -2.9937 | 0.3992 | 1.755 / 52.30 |  |
| 15 | -6.5717077 | 0.2996 | air | asphere |
| 16 | 2.1584 | 1.3306 | 1.618 / 63.39 |  |
| 17 | 3.1138 | 0.4737 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -3.11053E-02 | -1.94017E-02 | 1.3548E-03 |
| 3 | 0 | -6.35979E-03 | 2.552E-03 | 7.70975E-03 |
| 12 | 0 | 1.52703E-04 | -6.39236E-05 | 4.26605E-04 |
| 15 | 0 | 3.24254E-02 | 4.4179E-03 | 1.31113E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.44 | mm | 0.01728 | printed | Table 1A |
| magnification | magnification | object at the printed distance | -0.028 |  | 0.0002 | printed | Table 1A |
| bfl | back focal length | object at infinity | 0.4334 | mm | 0.00173 | printed | Table 1A |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric surfaces are printed as curvatures; the radius here is 1 divided by the curvature.
- The patent prints the indices at the d line and the wavelength 546.1 nm as reference. The printed
  focal length and distances follow from the d-line indices within the tolerance given.
- Printed for the same lens: entrance pupil diameter 0.6489 mm, 1.6053 mm behind the first surface.
- The patent prints an image height of 1.2072 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
