# Wide-angle lens with a three-color prism for a multispectral camera, 7.3 mm, 60°

- lens: US6215597B1/table-6
- source: US6215597B1
- example: Tables 6 to 8 in text.md
- type: multispectral camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.55
- reading: AI

## Description

A complete lens for a camera by Duncan Technologies that takes green, red and near infrared pictures
of the same view at once. Two negative lenses in front leave room for a thick glass prism that parts
the colors behind the lens. A last thin lens in front of each sensor makes the three pictures
equally large. The field is 60° wide and nearly free of distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 550 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 2.4 mm
  for drawings.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

| position | wavelength (um) | d15 | d18 |
|---|---|---|---|
| 1 | 0.55 | 0.7904 | 0.0045 |
| 2 | 0.63 | 0.5983 | 0.1918 |
| 3 | 0.85 | 0 | 0.796 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.89114 | 3 | 1.5725 / 57.55 |  |
| 2 | 19.09028 | 5.019351 | air |  |
| 3 | 170.0669 | 1.99998 | 1.6229 / 58.06 | asphere |
| 4 | 16.06152 | 27.8568 | air |  |
| 5 | -60.58913 | 2.4 | 1.6516 / 58.52 |  |
| 6 | 20.62192 | 5.8 | 1.7552 / 27.58 |  |
| 7 | -55.68347 | 25.75514 | air |  |
| 8 | infinity | 2.736807 | air | stop |
| 9 | 187.0437 | 5.2 | 1.523 / 51.49 |  |
| 10 | -10.67661 | 2.2 | 1.805 / 25.43 |  |
| 11 | -38.63693 | 7.863017 | air |  |
| 12 | 139.4467 | 7.805505 | 1.6229 / 58.08 |  |
| 13 | -16.9678 | 1.5 | air | asphere |
| 14 | infinity | 35.335 | 1.6034 / 38.03 | color separating prism |
| 15 | infinity | d15 | air |  |
| 16 | infinity | 1.5 | 1.7847 / 25.78 |  |
| 17 | -78.69214 | 5.235 | air |  |
| 18 | infinity | d18 | air |  |

Materials are the refractive index at the d line and the Abbe number.

| surface | K | A2 | A4 | A6 |
|---|---|---|---|---|
| 3 | 154.566 | 8.1E-03 | 3.0566E-05 | -2.2647E-08 |
| 13 | -0.8011 | 5E-04 | 1.4155E-05 | -1.0778E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | paraxial distance of the image from surface 18 | position 1, wavelength 0.55 um | 0.0045 | mm | 0.13 | printed | D18 in Table 8, text.md |
| image_distance_2 | paraxial distance of the image from surface 18 | position 2, wavelength 0.63 um | 0.1918 | mm | 0.13 | printed | D18 in Table 8, text.md |
| image_distance_3 | paraxial distance of the image from surface 18 | position 3, wavelength 0.85 um | 0.796 | mm | 0.13 | printed | D18 in Table 8, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length. The table gives 7.25 mm. A ray 30° off the axis then lands
  4.188 mm from the middle; a lens without any distortion would give 4.187 mm. That proves the
  aspheric terms, the second-order ones among them.
- The calculated image lies 0.05 to 0.12 mm behind the printed plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
