# Reproduction lens, 8 elements, 100 mm, f/5.6

- lens: US3941457A/example-4
- source: US3941457A
- example: Example IV in text.md
- type: reproduction lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5.6
- magnification: -0.5
- wavelength_um: 0.5461
- reading: AI

## Description

A symmetrical lens for copying at the magnification 1:2, by Nippon Kogaku Kabushiki Kaisha, from the
patent "Symmetrical type four-component lens system". It has 8 elements with spherical surfaces
only, and its glasses are chosen for a very small color error in the light of 436, 546 and 656 nm.
The focal length is 100 mm at f/5.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), which the patent calls E. It does not say for which
  line the Abbe number is.

## System

- Object at a distance of 270.2537 from surface 1.
- Stop: 2.4725 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.434 | 13.541 | 1.61521 / 58.6 | element 1 |
| 2 | -224.569 | 1.648 | 1.52365 / 52.8 | element 2 |
| 3 | 16.735 | 1.001 | air |  |
| 4 | 25.775 | 2.355 | 1.44786 / 67.2 | element 3 |
| 5 | 12.01 | 4.828 | 1.43497 / 94.9 | element 4 |
| 6 | 48.005 | 4.945 | air |  |
| 7 | -48.954 | 5.534 | 1.43497 / 94.9 | element 5 |
| 8 | -11.728 | 1.707 | 1.44786 / 67.2 | element 6 |
| 9 | -25.993 | 1.001 | air |  |
| 10 | -17.83 | 1.707 | 1.52365 / 52.8 | element 7 |
| 11 | 227.977 | 13.423 | 1.61521 / 58.6 | element 8 |
| 12 | -25.484 | 123.0119 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: it lies between the second and the third component; its exact place in this space is not
  printed.
- The patent prints the magnification but not the object distance. It is calculated here from the
  table and the magnification, and so is the image distance.
- The patent also prints the indices at 435.8 and 656.3 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
