# Microscope objective, 22 elements, 9 mm, NA 1.3

- lens: US9746658B2/objective-18
- source: US9746658B2
- example: Objective 18
- type: microscope objective
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- numerical_aperture: 1.3
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Objective for microscope". It has 22
elements with spherical surfaces only. The focal length is 9 mm, the numerical aperture on the side
of the specimen 1.3. The printed magnification is 20. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 23.4.
- Field: image heights up to 0.75.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.0532 | 4.558 | 1.88306 / 40.76 | element 1, patent surface 37 |
| 2 | 7763.5563 | 0.1 | air | patent surface 36 |
| 3 | 20.5477 | 4.983 | 1.73806 / 32.26 | element 2, patent surface 35 |
| 4 | 19.1249 | 4.884 | air | patent surface 34 |
| 5 | 81.3258 | 0.8 | 1.75504 / 52.32 | element 3, patent surface 33 |
| 6 | 22.5743 | 4.288 | air | patent surface 32 |
| 7 | -109.7621 | 0.8 | 1.61803 / 63.33 | element 4, patent surface 31 |
| 8 | 38.7296 | 32.834 | air | patent surface 30 |
| 9 | 48.9189 | 6.381 | 1.73806 / 32.26 | element 5, patent surface 29 |
| 10 | 129.8157 | 0.8 | 1.49702 / 81.54 | element 6, patent surface 28 |
| 11 | 30.8961 | 9.271 | air | patent surface 27 |
| 12 | -18.1926 | 5.69 | 1.73806 / 32.26 | element 7, patent surface 26 |
| 13 | -68.6319 | 9.316 | 1.49702 / 81.54 | element 8, patent surface 25 |
| 14 | -38.5544 | 0.717 | air | patent surface 24 |
| 15 | -187.4254 | 21.077 | 1.43876 / 94.93 | element 9, patent surface 23 |
| 16 | -29.3182 | 4.195 | 1.63779 / 42.41 | element 10, patent surface 22 |
| 17 | -38.5369 | 0.1 | air | patent surface 21 |
| 18 | -787.6851 | 13.061 | 1.43876 / 94.93 | element 11, patent surface 20 |
| 19 | -43.7277 | 0.8 | 1.75504 / 52.32 | element 12, patent surface 19 |
| 20 | -91.9859 | 0.1 | air | patent surface 18 |
| 21 | 179.2671 | 18.57 | 1.43876 / 94.93 | element 13, patent surface 17 |
| 22 | -48.4035 | 0.802 | 1.75504 / 52.32 | element 14, patent surface 16 |
| 23 | -161.2978 | 4.245 | 1.84676 / 23.78 | element 15, patent surface 15 |
| 24 | -92.5363 | 0.1 | air | patent surface 14 |
| 25 | 68.2221 | 20.013 | 1.43876 / 94.93 | element 16, patent surface 13 |
| 26 | -96.9456 | 1.528 | 1.63779 / 42.41 | element 17, patent surface 12 |
| 27 | 58.5812 | 18.52 | 1.43876 / 94.93 | element 18, patent surface 11 |
| 28 | -122.3257 | 0.195 | air | patent surface 10 |
| 29 | 56.288 | 10.229 | 1.5691 / 71.3 | element 19, patent surface 9 |
| 30 | 280.6407 | 0.142 | air | patent surface 8 |
| 31 | 30.3807 | 24.634 | 1.5691 / 71.3 | element 20, patent surface 7 |
| 32 | 43.6099 | 0.376 | air | patent surface 6 |
| 33 | 15.8839 | 13.886 | 1.88306 / 40.76 | element 21, patent surface 5 |
| 34 | 7.1989 | 1.365 | 1.51635 / 64.14 | element 22, patent surface 4 |
| 35 | infinity | 0.471 | 1.51486 / 41 | patent surface 3 |
| 36 | infinity | 0.17 | 1.52347 / 54.41 | patent surface 2 |
| 37 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.036 | printed | table or the text next to it |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.3 gives an RMS wavefront error of 0.005
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 30 and a magnification of 20.
