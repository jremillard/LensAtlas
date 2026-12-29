# Microscope objective, 14 elements, 17.98 mm

- lens: US8350904B2/embodiment-5
- source: US8350904B2
- example: Embodiment 5 in text.md
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.98
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Microscope for virtual-slide creating
system". It has 14 elements with spherical surfaces only. The focal length is 17.98 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign: surface 1 here is surface 23 of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 32.364.
- Field: image heights up to 1.25.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.6639 | 6.2002 | 1.673 / 38.15 | element 1 |
| 2 | 89.4578 | 2.8792 | 1.51633 / 64.14 | element 2 |
| 3 | 49.4408 | 0.4711 | air |  |
| 4 | 23.1951 | 6.7506 | 1.43875 / 94.93 | element 3 |
| 5 | -269.0801 | 2.2529 | 1.6779 / 55.34 | element 4 |
| 6 | 13.4674 | 8.0005 | air |  |
| 7 | -17.6631 | 1.4623 | 1.6134 / 44.27 | element 5 |
| 8 | 75.1969 | 6.0817 | 1.43875 / 94.93 | element 6 |
| 9 | -20.5004 | 0.1 | air |  |
| 10 | 23.158 | 11.1972 | 1.43875 / 94.93 | element 7 |
| 11 | -16.3 | 1.5162 | 1.7725 / 49.6 | element 8 |
| 12 | -93.3973 | 0.1237 | air |  |
| 13 | 42.3002 | 6.8945 | 1.43875 / 94.93 | element 9 |
| 14 | -24.5253 | 1.1724 | 1.6134 / 44.27 | element 10 |
| 15 | 25.8669 | 9.1035 | 1.497 / 81.54 | element 11 |
| 16 | -24.4853 | 0.9221 | air |  |
| 17 | 24.4816 | 4.4545 | 1.56907 / 71.3 | element 12 |
| 18 | 60.6772 | 0.2919 | air |  |
| 19 | 10.3743 | 8.1166 | 1.6779 / 55.34 | element 13 |
| 20 | 6.9771 | 5.7708 | 1.83481 / 42.71 | element 14 |
| 21 | 7.0516 | 1.1279 | air |  |
| 22 | infinity | 0.17 | 1.521 / 56.02 |  |
| 23 | infinity | 0.0001 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.98 | mm | 0.0719 | printed | the lens table of Embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08350904-5.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the drawing of the patent prints a view field of 2.5 mm at the specimen, a diameter.
- Aperture: the drawing of the patent prints numerical aperture 0.9 at the specimen.
