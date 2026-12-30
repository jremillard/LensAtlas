# Telecentric camera lens for fluorescence, magnification 0.1, f/2.8

- lens: US7808724B2/embodiment-2
- source: US7808724B2
- example: Second embodiment, table 2A in text.md
- type: imaging lens
- elements: 5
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

- Object at a distance of 1260.628 from surface 1.
- Stop: surface 1.
- Numerical aperture at the object 0.0176.
- Field: object heights up to 59.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 22.23 | air | stop |
| 2 | infinity | 9.779 | 1.64906 | S-BAM12, element 1 |
| 3 | -578.31 | 15 | air |  |
| 4 | infinity | 4 | 1.46301 | fused silica, filter |
| 5 | infinity | 15 | air |  |
| 6 | 107.98 | 17.502 | 1.65684 | S-BSM71, element 2 |
| 7 | -107.98 | 9 | 1.77425 | cemented, S-TIH4, element 3 |
| 8 | infinity | 140.095 | air |  |
| 9 | 24.25 | 11.195 | 1.76779 | S-LAM54, element 4 |
| 10 | infinity | 3.5 | 1.74599 | cemented, S-TIH10, element 5 |
| 11 | 20.31 | 6.5 | air |  |
| 12 | infinity | 0.76 | 1.52978 | D 263, cover glass of the sensor |
| 13 | infinity | 0.94 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | 488 nm | 126 | mm | 0.7 | printed | Second embodiment, table 2A in text.md |
| m | magnification | object at 1260.63 mm | -0.1 |  | 0.003 | printed | Second embodiment, table 2A in text.md |
| image | distance of the focus from the last surface | object at 1260.63 mm | 0.94 | mm | 0.03 | printed | Second embodiment, table 2A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The glass names in the remarks are printed (OHARA names). The indices are the printed ones at 488
  nm. At 514 nm: 1.64591, 1.46158, 1.65417, 1.76798, 1.76434, 1.74016, 1.52747. At 588 nm: 1.63927,
  1.45845, 1.64847, 1.75514, 1.75696, 1.72819, 1.52308 (in the order of the glasses in the table).
- Diameters printed, surface by surface: 45.6, 60, 60, 60, 60, 60, 60, 60, 30, 22, 17, 14, 14 mm.
- The object edge at 59.9 mm lands 5.999 mm from the axis; the picture circle is printed as 12.0 mm
  across. Spots at full aperture over the field: at most 0.0021, 0.0030 and 0.0037 mm rms at 488,
  514 and 588 nm; the text says that most rays lie within 0.0075 mm.
- Printed numerical apertures: 0.018 at the object, 0.176 at the image. 0.0176 fits 0.176 and the
  magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
