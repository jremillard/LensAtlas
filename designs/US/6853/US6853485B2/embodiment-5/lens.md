# Whole endoscope with one relay, 6 pieces of glass or plastic, 70 degrees

- lens: US6853485B2/embodiment-5
- source: US6853485B2
- example: Embodiment 5, table 5 in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.015
- object_field_mm: 3.0
- wavelength_um: 0.5461
- reading: AI

## Description

A whole rigid endoscope: objective, field lens and relays, drawn up as one system instead of
separate parts that are each corrected. That needs far fewer and weaker curves. The entrance pupil
lies in front of the first lens, which leaves room for a prism that turns the view.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm). The Abbe number is as printed.

## System

- Object at a distance of 6 from surface 1.
- Stop: surface 1.
- Aperture: 0.18 mm diameter at the stop.
- Field: object heights up to 4.201.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air |  |
| 2 | infinity | 3 | 1.7162 / 53.2 | LAK8 |
| 3 | infinity | 1.5 | 1.7762 / 49.3 | LAH66 |
| 4 | -4 | 0.2 | air |  |
| 5 | 13.5 | 1.5 | 1.7762 / 49.3 | LAH66 |
| 6 | -13.5 | 9.5 | air |  |
| 7 | infinity | 1.5 | 1.7762 / 49.3 | LAH66 |
| 8 | -10.9 | 30.8 | air |  |
| 9 | infinity | 1.2 | 1.8097 / 30.2 | LASF32 |
| 10 | 8.8 | 2 | 1.5914 / 61.0 | SK5 |
| 11 | -8.47 | 42.55 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -5.492 | mm | 0.038444 | printed | EFL |
| bf | image distance |  | 42.55 | mm | 0.21275 | printed | TH of the last surface |
| m | magnification |  | 1 |  | 0.01 | printed | Table 20, column 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective, field lenses and relays are designed together, so the parts do not form good
  pictures one by one.
- The indexes are those of the same tables in US5633754A, an earlier patent of the family, which
  prints them with four decimals. The table of indexes here has three.
- The aperture is the diameter of the entrance pupil in the table.
- Total field of view 70 degrees, numerical aperture 0.015 at the image (Table 20).
- The largest object height is half of the diameter of the object plane in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
