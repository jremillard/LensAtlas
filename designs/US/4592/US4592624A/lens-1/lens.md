# Microscope objective, 5 elements, 100 mm

- lens: US4592624A/lens-1
- source: US4592624A
- example: Lens table 1 of the patent
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nippon Kogaku K.K. from the patent "Objective lens for microscope of low
magnification". It has 5 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 15.
- Field: image heights up to 4.666.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.667 | 4.027 | 1.49782 / 82.3 | element 1, patent surface 8 |
| 2 | -24.16 | 1.342 | 1.75692 / 31.7 | element 2, patent surface 7 |
| 3 | -122.141 | 0.067 | air | patent surface 6 |
| 4 | 14.764 | 2.684 | 1.54739 / 53.6 | element 3, patent surface 5 |
| 5 | 50.333 | 19.194 | air | patent surface 4 |
| 6 | -7.651 | 2.953 | 1.90265 / 35.8 | element 4, patent surface 3 |
| 7 | 5.235 | 22.683 | 1.60342 / 38.1 | element 5, patent surface 2 |
| 8 | -12.08 | 13.423 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table or the text next to it |

## Printed but not compared

- Distance of 13.423 after the last surface: the paraxial focus is at -26.429. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 2.5 with the image 262.846 behind the lens. The patent uses the objective without a
  tube lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it is 2 × focal length × numerical aperture, with the printed numerical aperture of
  0.075.
- Field: the plots of the patent are labelled up to an image height of 9, at a magnification of 2.5
  and for a lens of which specimen and image are 254 apart. They are 329.2 apart in the scale of
  this table, so the height is larger in the same ratio.
