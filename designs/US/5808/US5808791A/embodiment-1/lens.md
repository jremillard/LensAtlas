# Microscope relay lens, magnification 1, by Olympus

- lens: US5808791A/embodiment-1
- source: US5808791A
- example: First and fifth embodiment, FIGS. 6 and 17, in text.md
- type: microscope relay lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.04
- object_field_mm: 22
- wavelength_um: 0.5876
- reading: AI

## Description

A relay for the inside of inverted microscopes, by Olympus, from the patent "Microscope apparatus".
It takes the first image of the microscope and makes a second one of the same size in front of the
eyepiece. On the way it makes a picture of the pupil of the objective at a place that can be
reached, where phase plates and similar parts can be put in. The light between the last two groups
is parallel, so their distance can be changed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 17.7569 from surface 1.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Numerical aperture at the object 0.04.
- Field: object heights up to 11.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.631 | 5.2 | 1.60311/60.7 |  |
| 2 | -33.574 | 2.7 | 1.80518/25.43 |  |
| 3 | -86.478 | 7.5 | air |  |
| 4 | 20.316 | 7.11 | 1.744/44.73 |  |
| 5 | 130.487 | 2.97 | 1.741/52.68 |  |
| 6 | 14.935 | 107.09 | air |  |
| 7 | -172.563 | 3.24 | 1.50847/60.83 |  |
| 8 | 38.325 | 5.72 | air |  |
| 9 | 51.848 | 7.51 | 1.456/90.31 |  |
| 10 | -27.45 | 3.04 | 1.50847/60.83 |  |
| 11 | -39.564 | 35.1631 | air |  |
| 12 | 54.9349 | 3 | 1.48749/70.2 |  |
| 13 | 278.88 | 0.3359 | air |  |
| 14 | 32.9209 | 6 | 1.72342/37.95 |  |
| 15 | -90.9349 | 2.6 | 1.7185/33.52 |  |
| 16 | 25.9272 | 150.5374 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.01 | printed | text |
| f_pupil_relay | focal length of the pupil relay lens | surfaces 1 to 6 | 87.017 | mm | 0.696 | printed | text |
| f_image_relay_1 | focal length of the first unit of the image relay lens | surfaces 7 to 11 | 166.558 | mm | 1.332 | printed | text |
| f_image_relay_2 | focal length of the second unit of the image relay lens | surfaces 12 to 16 | 180 | mm | 1.44 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the same table for the first and the fifth embodiment. It is read from the
  fifth, because the first has a printing error in the third radius.
- Stop: the pupil plane lies between the surfaces 6 and 7. The patent only gives limits for its
  place, 40 and 20.
- Magnification: the patent prints 1. The picture is upside down, so -1 is used.
- The object is the first image of the microscope, made by the objective and the imaging lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
