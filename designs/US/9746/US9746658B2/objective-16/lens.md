# Microscope objective, 25 elements, 4.5 mm, NA 1.3

- lens: US9746658B2/objective-16
- source: US9746658B2
- example: Objective 16
- type: microscope objective
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- numerical_aperture: 1.3
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Objective for microscope". It has 25
elements with spherical surfaces only. The focal length is 4.5 mm, the numerical aperture on the
side of the specimen 1.3. The printed magnification is 40. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.7.
- Field: image heights up to 0.375.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.5056 | 2.741 | 1.88306 / 40.76 | element 1, patent surface 42 |
| 2 | -64.1504 | 0.1 | air | patent surface 41 |
| 3 | 12.0682 | 2.076 | 1.73806 / 32.26 | element 2, patent surface 40 |
| 4 | 15.448 | 0.8 | 1.43876 / 94.93 | element 3, patent surface 39 |
| 5 | 10.7606 | 2.177 | air | patent surface 38 |
| 6 | 41.8941 | 0.8 | 1.75504 / 52.32 | element 4, patent surface 37 |
| 7 | 12.7149 | 3.245 | air | patent surface 36 |
| 8 | -14.1045 | 0.8 | 1.60303 / 65.44 | element 5, patent surface 35 |
| 9 | -123.54 | 15.497 | air | patent surface 34 |
| 10 | 43.4343 | 0.8 | 1.49702 / 81.54 | element 6, patent surface 33 |
| 11 | 14.2396 | 4.969 | air | patent surface 32 |
| 12 | -11.7279 | 2.12 | 1.73806 / 32.26 | element 7, patent surface 31 |
| 13 | 33.1761 | 4.491 | 1.60303 / 65.44 | element 8, patent surface 30 |
| 14 | -22.1833 | 2.268 | air | patent surface 29 |
| 15 | -170.5645 | 11.959 | 1.43876 / 94.93 | element 9, patent surface 28 |
| 16 | -20.4571 | 2.386 | 1.75504 / 52.32 | element 10, patent surface 27 |
| 17 | -24.1614 | 0.1 | air | patent surface 26 |
| 18 | 111.0317 | 8.731 | 1.43876 / 94.93 | element 11, patent surface 25 |
| 19 | -25.9302 | 0.1 | air | patent surface 24 |
| 20 | -27.274 | 0.8 | 1.75504 / 52.32 | element 12, patent surface 23 |
| 21 | -109.2684 | 0.1 | air | patent surface 22 |
| 22 | 90.2641 | 12.129 | 1.43876 / 94.93 | element 13, patent surface 21 |
| 23 | -23.9768 | 1.331 | 1.75504 / 52.32 | element 14, patent surface 20 |
| 24 | -93.4075 | 4.073 | 1.84676 / 23.78 | element 15, patent surface 19 |
| 25 | -50.0401 | 2.993 | air | patent surface 18 |
| 26 | 61.1831 | 14.17 | 1.43876 / 94.93 | element 16, patent surface 17 |
| 27 | -33.3718 | 0.837 | 1.63779 / 42.41 | element 17, patent surface 16 |
| 28 | -112.1092 | 4.715 | 1.43876 / 94.93 | element 18, patent surface 15 |
| 29 | -45.7927 | 0.1 | air | patent surface 14 |
| 30 | 72.7399 | 6.993 | 1.5691 / 71.3 | element 19, patent surface 13 |
| 31 | -149.0681 | 0.8 | 1.63779 / 42.41 | element 20, patent surface 12 |
| 32 | 215.652 | 0.122 | air | patent surface 11 |
| 33 | 30.4567 | 10.007 | 1.5691 / 71.3 | element 21, patent surface 10 |
| 34 | -164.1406 | 0.891 | 1.63779 / 42.41 | element 22, patent surface 9 |
| 35 | 45.2412 | 0.222 | air | patent surface 8 |
| 36 | 13.0577 | 11.171 | 1.5691 / 71.3 | element 23, patent surface 7 |
| 37 | 16.1435 | 0.144 | air | patent surface 6 |
| 38 | 6.8342 | 6.054 | 1.88306 / 40.76 | element 24, patent surface 5 |
| 39 | 3.2441 | 0.652 | 1.51635 / 64.14 | element 25, patent surface 4 |
| 40 | infinity | 0.362 | 1.51486 / 41 | patent surface 3 |
| 41 | infinity | 0.17 | 1.52347 / 54.41 | patent surface 2 |
| 42 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.3 gives an RMS wavefront error of 0.002
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 30 and a magnification of 40.
