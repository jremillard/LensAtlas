# Infrared f-theta lens for drilling circuit boards, 100 mm, f/4, 10.6 µm

- lens: US6324015B1/embodiment-1
- source: US6324015B1
- example: Embodiment 1, Table 1, in text.md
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
germanium. The table runs from the turning mirror to the work.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The refractive indices are those at 10.6 µm, as printed: 2.403 for zinc selenide, 4.003 for
  germanium.

## System

- Object at infinity.
- Stop: 42.618 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.933 | 6.7 | 2.403 | zinc selenide |
| 2 | 147.995 | 28.9 | air |  |
| 3 | -264.85 | 4 | 2.403 | zinc selenide |
| 4 | 129.451 | 16.3 | air |  |
| 5 | -3994.603 | 7.9 | 4.003 | germanium |
| 6 | -217.271 | 1.8 | air |  |
| 7 | 93.96 | 7.2 | 2.403 | zinc selenide |
| 8 | 124.297 | 72.143 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | data of Embodiment 1, Table 1, in text.md |
| bf | paraxial image from the last surface |  | 72.143 | mm | 0.289 | printed | data of Embodiment 1, Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the point where the beam turns, between the two mirrors, at the printed distance in
  front of the first lens. The scan angle is the field angle.
- The patent prints an average wavefront error of 0.006 wavelengths in the middle of the field and
  0.07 in its corner.
- The aspheric terms of embodiments 3, 4 and 5 and of comparison examples A, B, C and F (Tables 5,
  7, 9, 15, 17, 19 and 24) are missing in the text, so those lenses are not here.
- The half field is 14.325 degrees along the sides and 20.25 degrees in the corner.
- Check of the scan: at 6.75, 13.5 and 20.25 degrees the beam lands at 11.8, 23.5 and 35.3 mm; the
  focal length times the angle gives 11.8, 23.6 and 35.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
