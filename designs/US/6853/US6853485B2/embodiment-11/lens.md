# Whole endoscope with three relays, 10 pieces of glass or plastic, 60 degrees

- lens: US6853485B2/embodiment-11
- source: US6853485B2
- example: Embodiment 11, table 11 in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.5
- numerical_aperture: 0.017
- object_field_mm: 6.0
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

- Object at a distance of 12 from surface 1.
- Stop: surface 1.
- Aperture: 0.2 mm diameter at the stop.
- Field: object heights up to 6.928.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air |  |
| 2 | infinity | 4.5 | 1.8126 / 25.2 | SF6 |
| 3 | infinity | 2 | 1.7762 / 49.3 | LAH66 |
| 4 | -4.3 | 0.2 | air |  |
| 5 | 38 | 1.5 | 1.7762 / 49.3 | LAH66 |
| 6 | -14 | 15 | air |  |
| 7 | infinity | 1.6 | 1.7762 / 49.3 | LAH66 |
| 8 | -14 | 27 | air |  |
| 9 | 50 | 1.2 | 1.8550 / 23.6 | TIH53 |
| 10 | 4.5 | 3 | 1.4985 / 81.2 | FPL51 |
| 11 | -4.7 | 28.8 | air |  |
| 12 | infinity | 2 | 1.7762 / 49.3 | LAH66 |
| 13 | -11 | 26.7 | air |  |
| 14 | infinity | 2 | 1.7762 / 49.3 | LAH66 |
| 15 | -9.9 | 27.3 | air |  |
| 16 | -14.7 | 2 | 1.7762 / 49.3 | LAH66 |
| 17 | -8 | 40.7 | air |  |
| 18 | infinity | 2 | 1.7762 / 49.3 | LAH66 |
| 19 | -20.33 | 50.4 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -5.739 | mm | 0.040173 | printed | EFL |
| bf | image distance |  | 50.4 | mm | 0.252 | printed | TH of the last surface |
| m | magnification |  | 0.5 |  | 0.005 | printed | Table 20, column 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The objective, field lenses and relays are designed together, so the parts do not form good
  pictures one by one.
- The indexes are those of the same tables in US5633754A, an earlier patent of the family, which
  prints them with four decimals. The table of indexes here has three.
- The aperture is the diameter of the entrance pupil in the table.
- Total field of view 60 degrees, numerical aperture 0.017 at the image (Table 20).
- The largest object height is half of the diameter of the object plane in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
