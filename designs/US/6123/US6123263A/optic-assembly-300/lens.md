# Bar code reader camera lens, 5 elements, 8 mm, f/9

- lens: US6123263A/optic-assembly-300
- source: US6123263A
- example: Optic assembly 300, FIG. 14, in text.md
- type: camera lens, bar code reader
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8
- f_number: 9
- wavelength_um: 0.59
- reading: AI

## Description

The camera lens of a hand-held reader for two-dimensional bar codes on mail, by Metanetics. Four
small glass elements stand on both sides of a pinhole of 1.17 mm, which gives a large depth of
field: codes are read from 65 to 290 mm. A coating on the first surface lets only orange light
through, the light in which the fluorescent ink glows.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 590 nm.

## System

- Object at a distance of 140 from surface 1.
- Stop: surface 5. Diameter 1.171.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.093 | 0.529 | 1.6727 | element 1, color filter coating |
| 2 | 3.635 | 0.609 | air |  |
| 3 | 6.995 | 2.389 | 1.8554 | element 2 |
| 4 | -5.834 | 1.714 | air |  |
| 5 | infinity | 2.114 | air | stop |
| 6 | -25.116 | 0.599 | 1.78472 | element 3 |
| 7 | 5.834 | 0.366 | air |  |
| 8 | 13.499 | 2.482 | 1.6405 | element 4 |
| 9 | -4.325 | 7.27 | air |  |
| 10 | infinity | 0.6 | 1.51289 | element 5, filter glass |
| 11 | infinity | 1.31 | air |  |

Materials are the refractive index. The patent names the glasses SF5, RAFD13 (here printed Roya, for
Hoya), SF11, LAK21 and BK7.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8 | mm | 0.05 | printed | text.md |
| image | paraxial image from the last surface | object at 140 mm | 1.31 | mm | 0.12 | printed | text.md, distance 330 to photosensor; best focus at 140 mm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the sizes of the radii and says concave or convex. The signs here are the ones
  that give the printed focal length and focus: elements 1 and 3 are hollow on both sides, elements
  2 and 4 bulge on both sides.
- The picture on the sensor is 4.8 x 3.6 mm. US6669093B1 prints the same lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
