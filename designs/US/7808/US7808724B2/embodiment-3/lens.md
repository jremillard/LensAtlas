# Telecentric camera lens for fluorescence, magnification 0.1, f/2.8

- lens: US7808724B2/embodiment-3
- source: US7808724B2
- example: Third embodiment, table 3A in text.md
- type: imaging lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.8
- wavelength_um: 0.488
- reading: AI

## Description

Camera lens for fluorescence pictures of biological samples, telecentric toward the sensor so that
its microlenses take in all the light. The sample is imaged at a tenth of its size onto a sensor
with a 12 mm picture circle. The filter stands where the light is nearly parallel. By ?, from the
patent "Spectroscopy lens for telecentric sensor".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 488 nm.

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.0176.
- Field: object heights up to 60.85.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.57 | 16.001 | 1.68171 | S-BAH32, element 1 |
| 2 | infinity | 11.661 | 1.62165 | cemented, S-BSM9, element 2 |
| 3 | 74.18 | 135.472 | air |  |
| 4 | infinity | 30.677 | air | stop |
| 5 | infinity | 12.33 | 1.49217 | S-FSL5, element 3 |
| 6 | -136.82 | 15 | air |  |
| 7 | infinity | 4 | 1.46301 | fused silica, filter |
| 8 | infinity | 15 | air |  |
| 9 | 98.2 | 18.389 | 1.65915 | S-LAL7, element 4 |
| 10 | -98.2 | 9 | 1.77425 | cemented, S-TIH4, element 5 |
| 11 | infinity | 109.488 | air |  |
| 12 | 23.93 | 11.282 | 1.75346 | S-LAM60, element 6 |
| 13 | infinity | 3.5 | 1.73861 | cemented, S-TIH18, element 7 |
| 14 | 19.92 | 6.5 | air |  |
| 15 | infinity | 0.76 | 1.52978 | D 263, cover glass of the sensor |
| 16 | infinity | 0.94 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | 488 nm | 72 | mm | 0.3 | printed | Third embodiment, table 3A in text.md |
| m | magnification | object at 600 mm | -0.1 |  | 0.003 | printed | Third embodiment, table 3A in text.md |
| image | distance of the focus from the last surface | object at 600 mm | 0.94 | mm | 0.03 | printed | Third embodiment, table 3A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The glass names in the remarks are printed (OHARA names). The indices are the printed ones at 488
  nm. At 514 nm: 1.67791, 1.61922, 1.49069, 1.46158, 1.65675, 1.76798, 1.75018, 1.73300, 1.52747. At
  588 nm: 1.66994, 1.61402, 1.48747, 1.45845, 1.65157, 1.75514, 1.74316, 1.72145, 1.52308 (in the
  order of the glasses in the table).
- Diameters printed, surface by surface: 60, 60, 50, 35.5, 60, 60, 60, 60, 60, 60, 60, 30, 22, 17,
  14, 14 mm.
- The object edge at 60.85 mm lands 6.001 mm from the axis; the picture circle is printed as 12.0 mm
  across. Spots at full aperture over the field: at most 0.0022, 0.0023 and 0.0028 mm rms at 488,
  514 and 588 nm; the text says that most rays lie within 0.0075 mm.
- Printed numerical apertures: 0.018 at the object, 0.176 at the image. 0.0176 fits 0.176 and the
  magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
