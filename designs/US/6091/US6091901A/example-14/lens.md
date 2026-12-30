# Zoom lens, 9 elements, 26.37 to 124.19 mm, f/4.6 to 13.15

- lens: US6091901A/example-14
- source: US6091901A
- example: Example 14 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 26.37 to 124.19
- f_number: 4.6 to 13.15
- half_field_deg: 33.2 to 7.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and photographing apparatus
having image stabilizing function". It has 9 elements and 4 aspheric surfaces. The focal length is
26.37 to 124.19 mm at f/4.6 to 13.15, with a half field of 33.2 to 7.9 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 26.37 | 4.6 | 33.2 | 1.75 | 3 | 13.18 | 5.98055 |
| 2 | 124.19 | 13.15 | 7.9 | 24.54 | 14.61 | 2 | 57.49155 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2090.727 | 1.2 | 1.74471 / 28.6 | element 1 |
| 2 | 20.793 | 0.6 | air |  |
| 3 | 21.642 | 3.49 | 1.69229 / 55.7 | element 2 |
| 4 | -101.899 | d4 | air |  |
| 5 | -56.374 | 1 | 1.85169 / 42.4 | element 3 |
| 6 | 22.627 | 1.89 | 1.847 / 23.8 | element 4 |
| 7 | 563.881 | 0.92 | air |  |
| 8 | 17.055 | 1.99 | 1.6687 / 44.1 | element 5 |
| 9 | 323.738 | 0.53 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -16.135 | 1 | 1.86337 / 30 | element 6, asphere |
| 12 | 104.653 | 0.32 | air |  |
| 13 | 82.894 | 2.61 | 1.487 / 70.4 | element 7 |
| 14 | -17.18 | 0.2 | air |  |
| 15 | -168.227 | 3.94 | 1.52677 / 66 | element 8 |
| 16 | -9.445 | d16 | air | asphere |
| 17 | -12.925 | 1.75 | 1.6779 / 55.3 | element 9, asphere |
| 18 | 60.418 | d18 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 4.9725 | -5.4287E-05 | -2.4259E-07 | 6.3938E-08 | -5.3304E-10 |
| 16 | 0 | 6.1865E-05 | -9.0031E-08 | 1.2319E-08 | 3.0825E-11 |
| 17 | 0 | -3.3412E-05 | -4.0845E-07 | 1.9364E-08 | -1.2106E-10 |
| 18 | 0 | -1.2451E-04 | 6.3974E-07 | -1.4243E-09 | -1.5577E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.37 | mm | 0.105 | printed | Example 14 in text.md |
| f_2 | focal length | position 2 | 124.19 | mm | 0.497 | printed | Example 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints B = 5.4287e-05 for surface 11 without a minus sign. It is read as negative: only
  then does the light come to a focus at both positions, and the other examples have a negative B
  there.
- The table was read by an AI from the text of the patent and traced before it was taken.
