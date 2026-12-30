# Lens of a camera for three colors with prism, 8 elements, 7.2 mm

- lens: US6215597B1/table-6
- source: US6215597B1
- example: Tables 6 to 8 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2027 to 7.2564
- wavelength_um: 0.5876
- reading: AI

## Description

The lens of a camera by Duncan Technologies that takes three pictures in green, red and infrared at
the same time, from the patent "Apparatus for forming a plurality of subimages having different
characteristics". A prism behind the lens divides the light. A thin lens in front of each sensor
stands at another place for each color. The focal length is about 7.2 mm (calculated).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

| position | focal length | d15 | d18 |
|---|---|---|---|
| 1 | 7.2564 | 0.7904 | 0.0045 |
| 2 | 7.2433 | 0.5983 | 0.1918 |
| 3 | 7.2027 | 0 | 0.796 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.89114 | 3 | 1.5725 / 57.55 | element 1 |
| 2 | 19.09028 | 5.019351 | air |  |
| 3 | 170.0669 | 1.99998 | 1.6229 / 58.06 | element 2, asphere |
| 4 | 16.06152 | 27.8568 | air |  |
| 5 | -60.58913 | 2.4 | 1.6516 / 58.52 | element 3 |
| 6 | 20.62192 | 5.8 | 1.7552 / 27.58 | element 4 |
| 7 | -55.68347 | 25.75514 | air |  |
| 8 | infinity | 2.736807 | air | stop |
| 9 | 187.0437 | 5.2 | 1.523 / 51.49 | element 5 |
| 10 | -10.67661 | 2.2 | 1.805 / 25.43 | element 6 |
| 11 | -38.63693 | 7.863017 | air |  |
| 12 | 139.4467 | 7.805505 | 1.6229 / 58.08 | element 7 |
| 13 | -16.9678 | 1.5 | air | asphere |
| 14 | infinity | 35.335 | 1.6034 / 38.03 | plate |
| 15 | infinity | d15 | air |  |
| 16 | infinity | 1.5 | 1.7847 / 25.78 | element 8 |
| 17 | -78.69214 | 5.235 | air |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 |
|---|---|---|---|---|
| 3 | 154.566 | 8.1E-03 | 3.0566E-05 | -2.2647E-08 |
| 13 | -0.8011 | 5E-04 | 1.4155E-05 | -1.0778E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 0.0045 | mm | 0.15 | printed | Table 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.1918 | mm | 0.15 | printed | Table 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.796 | mm | 0.15 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 1 is for light of 550 nm, position 2 for 630 nm and position 3 for 850 nm.
- The coefficient C_2 of the aspheres is part of the surface formula, on top of the radius. It is
  printed with one or two digits only (0.0005 for surface 13): half a step in its last digit moves
  the focus by 0.05 mm. That explains most of the calculated difference of 0.04 to 0.13 mm to the
  printed distance of the sensor. Without the two C_2 terms the picture is two to three times less
  sharp.
- The patent also has two sets of correcting lenses for a purchased camera lens (Tables 1 to 5).
  They are not in LensAtlas: the camera lens itself is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
