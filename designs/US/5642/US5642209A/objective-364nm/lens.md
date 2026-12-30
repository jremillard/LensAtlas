# Objective of a holographic pattern projector, 91 mm, f/1.1, 364 nm

- lens: US5642209A/objective-364nm
- source: US5642209A
- example: Appendix, objective section for 363.789 nm, in text.md
- type: objective
- elements: 5
- surfaces: sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 90.9082
- f_number: 1.1364
- half_field_deg: 0.913
- wavelength_um: 0.363789
- reading: AI

## Description

A system that projects several laser beams into a light-sensitive plastic. Their interference writes
a honeycomb pattern, for eyeglass lenses that let light through only from the front. This is the
front part for ultraviolet light: it brings the beams from a grating to small points.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The refractive indices are those at 363.789 nm, as printed.

## System

- Object at infinity.
- Stop: 10 in front of surface 1.
- Entrance pupil diameter 79.9992.
- Half field: 0.913 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 228.1174 | 11.517281 | 1.536451 | BK7 |
| 2 | infinity | 0.635 | air |  |
| 3 | 120.65 | 11.345023 | 1.536451 | BK7 |
| 4 | 267.081 | 0.635 | air |  |
| 5 | 78.3082 | 8 | 1.536451 | BK7 |
| 6 | 55.499 | 26.944376 | air |  |
| 7 | 62.7126 | 12.315787 | 1.536451 | BK7 |
| 8 | 119.7864 | 72.504404 | air |  |
| 9 | 29.6418 | 8.779575 | 1.536451 | BK7 |
| 10 | infinity | 17.5 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90.9082 | mm | 0.364 | printed | Appendix, objective section for 363.789 nm, in text.md |
| bf | paraxial image behind the last surface |  | 17.5144 | mm | 0.02 | printed | Appendix, objective section for 363.789 nm, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
