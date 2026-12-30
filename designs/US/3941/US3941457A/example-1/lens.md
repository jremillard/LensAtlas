# Reproduction lens, 8 elements, 100 mm, f/5.6

- lens: US3941457A/example-1
- source: US3941457A
- example: Example I in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5.6
- magnification: -1
- wavelength_um: 0.5461
- reading: AI

## Description

A symmetrical lens for copying at the magnification 1:1, by Nippon Kogaku Kabushiki Kaisha, from the
patent "Symmetrical type four-component lens system". It has 8 elements with spherical surfaces
only, and its glasses are chosen for a very small color error in the light of 436, 546 and 656 nm.
The focal length is 100 mm at f/5.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), which the patent calls E. It does not say for which
  line the Abbe number is.

## System

- Object at a distance of 177.1867 from surface 1.
- Stop: 3.189 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.285 | 7.972 | 1.69091 / 49.5 | element 1 |
| 2 | -217.425 | 1.812 | 1.61595 / 44.3 | element 2 |
| 3 | 17.394 | 1.051 | air |  |
| 4 | 26.816 | 2.682 | 1.51871 / 64.2 | element 3 |
| 5 | 12.901 | 5.001 | 1.48749 / 81.5 | element 4 |
| 6 | 46.384 | 6.378 | air |  |
| 7 | -46.384 | 5.001 | 1.48749 / 81.5 | element 5 |
| 8 | -12.901 | 2.682 | 1.51871 / 64.2 | element 6 |
| 9 | -26.816 | 1.051 | air |  |
| 10 | -17.394 | 1.812 | 1.61595 / 44.3 | element 7 |
| 11 | 217.425 | 7.972 | 1.69091 / 49.5 | element 8 |
| 12 | -23.285 | 177.1868 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: it lies between the second and the third component; its exact place in this space is not
  printed.
- The patent prints the magnification but not the object distance. It is calculated here from the
  table and the magnification, and so is the image distance.
- The patent also prints the indices at 435.8 and 656.3 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
