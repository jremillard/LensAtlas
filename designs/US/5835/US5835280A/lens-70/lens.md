# F-theta lens, 4 elements, 426.4 mm, for three colors

- lens: US5835280A/lens-70
- source: US5835280A
- example: Lens 70, TABLE 1A in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 426.4
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: AI

## Description

A scan lens (f-theta lens) by Eastman Kodak Company from the patent "F-theta lens", for a color
laser printer. A mirror with 10 faces turns beams of 458, 532 and 685 nm together over a line 12
inches long. It has 4 elements with spherical surfaces only. The focal length is 426.4 mm. The beam
that arrives is not parallel but converges to a point 995.7 mm behind the first glass surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -1019.7 from surface 1.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 24 | air | stop |
| 2 | -33.0678 | 10.634 | 1.529 / 77 | element 1 |
| 3 | -44.642 | 0.925 | air |  |
| 4 | -341.05 | 7.654 | 1.641 / 60.1 | element 2 |
| 5 | -85.6131 | 0.836 | air |  |
| 6 | 423.736 | 12.55 | 1.785 / 26.1 | element 3 |
| 7 | 129.48 | 6.034 | air |  |
| 8 | 139.081 | 19.689 | 1.62 / 36.4 | element 4 |
| 9 | 403.727 | 316.013 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 426.4 | mm | 1.71 | printed | Lens 70, TABLE 1A in text.md |
| ih_1 | image height of the chief ray, magnitude | 9 deg | 50.119 | mm | 0.6 | printed | TABLE 1B in text.md, mean of both sides |
| ih_2 | image height of the chief ray, magnitude | 18 deg | 101.404 | mm | 0.6 | printed | TABLE 1B in text.md, mean of both sides |
| ih_3 | image height of the chief ray, magnitude | 27 deg | 154.927 | mm | 1 | printed | TABLE 1B in text.md, mean of both sides |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the sum of two printed distances: 153.053 to a mirror and 162.96 from there.
- The object distance is negative: the beam converges to the line direction waist, 995.7 mm behind
  the first glass surface (green), which is 1019.7 mm behind the mirror face.
- The numbers of the table fit the d line. The patent names the glasses: PK-51A, LAK-21, SFL56 and
  F-2. With the printed indices the focal length is 426.49 and the image lies 315.52 behind the
  lens; 316.013 is printed.
- Left out: a mirror 153.053 mm behind the lens, tilted by 7 degrees, with a radius of 190.5 mm
  across the scan line and none along it. It folds the beam and makes the lines keep their places
  when a mirror face is tilted. Along the scan line it changes nothing, so this file is right for
  that direction only.
- The printed heights are for a mirror wheel with an inner radius of 32.85 mm, whose face moves a
  little while it turns. The two sides therefore differ by 0.1 to 0.6 mm; the mean is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
