# Zoom lens, 8 elements, 23.912 to 48.8 mm, f/4.06 to 5.6

- lens: US5721642A/embodiment-16
- source: US5721642A
- example: Embodiment 16 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 23.912 to 48.8
- f_number: 4.06 to 5.6
- half_field_deg: 41.41 to 23.865
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 8 elements and 1 aspheric
surface. The focal length is 23.912 to 48.8 mm at f/4.06 to 5.6, with a half field of 41.41 to
23.865 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d6 | d8 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 25.61 | infinity | 4.06 | 41.41 | 25.03527 | 4.90539 | 45.45066 |
| 2 | 35 | infinity | 4.69 | 31.925 | 11.75045 | 4.45554 | 54.89754 |
| 3 | 48.8 | infinity | 5.6 | 23.865 | 1.6116 | 3.80098 | 68.64315 |
| 4 | 23.912 | 381.4965 | not given | not given | 28.14368 | 1.79698 | 45.45305 |
| 5 | 32.303 | 385.7843 | not given | not given | 14.73325 | 1.47275 | 54.90199 |
| 6 | 43.92 | 382.8321 | not given | not given | 4.7173 | 0.69528 | 68.65208 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.0036 | 2.6507 | 1.6935 / 53.8 | element 1 |
| 2 | 15.3447 | 5.85 | air | asphere |
| 3 | 36.9646 | 2.3412 | 1.78797 / 47.5 | element 2 |
| 4 | 24.6442 | 4.4493 | air |  |
| 5 | 23.7865 | 4.0233 | 1.73038 / 25.5 | element 3 |
| 6 | 42.9447 | d6 | air |  |
| 7 | 146.1275 | 2.1985 | 1.49782 / 82.5 | element 4 |
| 8 | -41.3538 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 22.8142 | 5 | 1.58267 / 46.4 | element 5 |
| 11 | -43.2776 | 0.9 | air |  |
| 12 | -25.4294 | 8 | 1.75692 / 31.6 | element 6 |
| 13 | 28.8306 | 1.75 | air |  |
| 14 | -50.2391 | 2.7159 | 1.59319 / 67.9 | element 7 |
| 15 | -17.9559 | 1.1 | air |  |
| 16 | -65.7206 | 2.0333 | 1.49782 / 82.5 | element 8 |
| 17 | -30.7708 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4129 | -7.3809E-10 | 3.5998E-14 | -4.7697E-12 | 1.85E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.61 | mm | 0.102 | printed | Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 48.8 | mm | 0.195 | printed | Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the spaces prints the focal length 25.50 for position 1, the head of the table 25.61.
  The surfaces give 25.609.
- The near positions: the patent prints the distance from the object to the image plane. The object
  distance from surface 1 is calculated from it. The traced image then falls on the same plane as at
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
