# Infrared f-theta lens for drilling circuit boards, 100 mm, f/4, 10.6 µm

- lens: US6324015B1/comparison-e
- source: US6324015B1
- example: Comparison Example E, Table 22, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 20.25
- wavelength_um: 10.6
- reading: AI

## Description

An f-theta lens by Fuse for a carbon dioxide laser. Two turning mirrors move the beam over a field
of 50 x 50 mm, and the pulses drill holes into circuit boards. The lenses are zinc selenide and
germanium. The patent shows this one as a worse example for comparison. The table runs from the
turning mirror to the work.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The refractive indices are those at 10.6 µm, as printed: 2.403 for zinc selenide, 4.003 for
  germanium.

## System

- Object at infinity.
- Stop: 31.75 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.694 | 6.9 | 2.403 | zinc selenide |
| 2 | 189.736 | 31.6 | air |  |
| 3 | -275.509 | 4 | 2.403 | zinc selenide |
| 4 | 125.159 | 19.3 | air |  |
| 5 | 3311.345 | 8.1 | 4.003 | germanium |
| 6 | -254.034 | 1 | air |  |
| 7 | 90.907 | 7.5 | 2.403 | zinc selenide |
| 8 | 118.211 | 66.42 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | data of Comparison Example E, Table 22, in text.md |
| bf | paraxial image from the last surface |  | 66.42 | mm | 0.266 | printed | data of Comparison Example E, Table 22, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the point where the beam turns, between the two mirrors, at the printed distance in
  front of the first lens. The scan angle is the field angle.
- The patent prints an average wavefront error of 0.015 wavelengths in the middle of the field and
  0.048 in its corner.
- The aspheric terms of embodiments 3, 4 and 5 and of comparison examples A, B, C and F (Tables 5,
  7, 9, 15, 17, 19 and 24) are missing in the text, so those lenses are not here.
- The half field is 14.325 degrees along the sides and 20.25 degrees in the corner.
- Check of the scan: at 6.75, 13.5 and 20.25 degrees the beam lands at 11.8, 23.5 and 35.3 mm; the
  focal length times the angle gives 11.8, 23.6 and 35.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
