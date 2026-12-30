# Objective of a holographic pattern projector, 98 mm, f/1.2, 442 nm

- lens: US5642209A/objective-442nm
- source: US5642209A
- example: Lens data for elements 11 to 14, in text.md
- type: objective
- elements: 4
- surfaces: sphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 98.0392
- f_number: 1.2255
- half_field_deg: 0.5955
- wavelength_um: 0.441567
- reading: AI

## Description

A system that projects several laser beams into a light-sensitive plastic. Their interference writes
a honeycomb pattern, for eyeglass lenses that let light through only from the front. This is the
front part: it brings the beams from a grating to small points.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The refractive indices are those at 441.567 nm, as printed.

## System

- Object at infinity.
- Stop: 0.635 in front of surface 1.
- Entrance pupil diameter 80.
- Half field: 0.5955 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 210.2031 | 9.1216 | 1.821978 | element 11, SF56A |
| 2 | 1068.6881 | 0.635 | air |  |
| 3 | 109.0557 | 10.1988 | 1.821978 | element 12, SF56A |
| 4 | 214.6461 | 6.5157 | air |  |
| 5 | -911.7446 | 8 | 1.821978 | element 13, SF56A |
| 6 | 1238.2489 | 84.6423 | air |  |
| 7 | 51.3943 | 11.7881 | 1.821978 | element 14, SF56A |
| 8 | 180.1305 | 28.6949 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 98.0392 | mm | 0.392 | printed | Lens data for elements 11 to 14, in text.md |
| bf | paraxial image behind the last surface |  | 28.7011 | mm | 0.02 | printed | Lens data for elements 11 to 14, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The points lie behind a grating at the stop. The angle of 0.5955 degrees is that of the beams from
  the grating.
- The table was read by an AI from the text of the patent and traced before it was taken.
