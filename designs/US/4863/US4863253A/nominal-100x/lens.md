# Reflecting microscope objective, 2 elements, NA 0.71

- lens: US4863253A/nominal-100x
- source: US4863253A
- example: Nominal 100x
- type: microscope objective
- elements: 2
- surfaces: mirror
- materials: mirror
- configurations: 1
- object: finite
- numerical_aperture: 0.71
- wavelength_um: 0.5876
- reading: AI

## Description

A reflecting microscope objective by Spectra-Tech, Inc. from the patent "High magnification
reflecting microscope objective having a dual magnification mode and zoom magnification capability".
It has 2 elements, both mirrors, and is reflected four times. The numerical aperture on the side of
the specimen is 0.71. Object and image are both at finite distances.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along the axis. After a mirror the light runs the
  other way, so thicknesses are negative until the next mirror. The material after a mirror is the
  one before it.
- The surfaces are in the order of the patent.

## System

- Object at a distance of 185.12 from surface 1.
- Stop: not read here. Use surface 1. No expected value depends on it.
- Aperture: no expected value depends on it. Use an entrance pupil of 9.26 mm for drawings.
- Field: not read here.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.2872 | -11.901 | mirror | element 1 |
| 2 | 17.981 | 11.901 | mirror | element 2 |
| 3 | 5.2872 | -11.901 | mirror | element 1 |
| 4 | 17.981 | 21.782 | mirror | element 2, to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance from the last surface of the table to the paraxial image |  | 21.782 | mm | 0.0871 | printed | last distance of the table |

## Printed but not compared

- Magnification 100: only a nominal value. The table gives 105.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent measures the distance to the specimen, 9.881 mm, from the small mirror. The last
  thickness here starts at the large mirror, so it is 11.901 + 9.881.
- The two mirrors are listed twice, because the light meets each of them twice.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
