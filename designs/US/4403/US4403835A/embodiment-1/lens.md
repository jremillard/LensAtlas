# Microscope objective, 5 elements, 1 mm, NA 0.4

- lens: US4403835A/embodiment-1
- source: US4403835A
- example: Embodiment 1
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nippon Kogaku K.K. from the patent "Objective lens for microscope". It has
5 elements with spherical surfaces only. The focal length is 1 mm, the numerical aperture on the
side of the specimen 0.4. The printed magnification is 10.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.8.
- Field: image heights up to 0.05137.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9521 | 0.3139 | 1.5168 / 64.2 | element 1, patent surface 8 |
| 2 | -0.879 | 0.2797 | 1.79631 / 40.8 | element 2, patent surface 7 |
| 3 | -3.8813 | 0.8653 | air | patent surface 6 |
| 4 | 2.0808 | 0.2854 | 1.6968 / 55.6 | element 3, patent surface 5 |
| 5 | -2.0808 | 0.0708 | air | patent surface 4 |
| 6 | 0.6849 | 0.234 | 1.6228 / 56.9 | element 4, patent surface 3 |
| 7 | -2.0148 | 0.274 | 1.7847 / 26.1 | element 5, patent surface 2 |
| 8 | 0.9018 | 0.3596 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.3596 after the last surface: the paraxial focus is at 0.30887. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.4 gives an RMS wavefront error of 0.028
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled with a field number of 18. The height is half of it,
  divided by the magnification of 20 in the claim and the real focal length of 8.76, because the
  table is scaled to a focal length of 1. The table itself prints a magnification of 10, which does
  not fit that focal length.
