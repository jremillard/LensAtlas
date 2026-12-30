# Telecentric camera lens for fluorescence, magnification 0.5, f/2.8

- lens: US7808724B2/embodiment-1
- source: US7808724B2
- example: First embodiment, table 1A in text.md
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
its microlenses take in all the light. The sample is imaged at half size onto a sensor with a 12 mm
picture circle. The filter stands where the light is nearly parallel. By ?, from the patent
"Spectroscopy lens for telecentric sensor".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 488 nm.

## System

- Object at a distance of 265 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.0885.
- Field: object heights up to 12.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 11.315 | 1.75057 | S-LAL61, element 1 |
| 2 | -195.54 | 15 | air |  |
| 3 | infinity | 4 | 1.46301 | fused silica, filter |
| 4 | infinity | 15 | air |  |
| 5 | 113.28 | 17.089 | 1.64996 | S-BSM36, element 2 |
| 6 | -113.28 | 9 | 1.80596 | cemented, S-TIH11, element 3 |
| 7 | infinity | 167.186 | air | stop |
| 8 | 21.3 | 12.179 | 1.81834 | S-LAH63, element 4 |
| 9 | infinity | 3.5 | 1.87144 | cemented, S-TIH53, element 5 |
| 10 | 18.37 | 6.5 | air |  |
| 11 | infinity | 0.76 | 1.52978 | D 263, cover glass of the sensor |
| 12 | infinity | 0.94 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | 488 nm | 138 | mm | 0.7 | printed | First embodiment, table 1A in text.md |
| m | magnification | object at 265 mm | -0.5 |  | 0.003 | printed | First embodiment, table 1A in text.md |
| image | distance of the focus from the last surface | object at 265 mm | 0.94 | mm | 0.03 | printed | First embodiment, table 1A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The glass names in the remarks are printed (OHARA names). The indices are the printed ones at 488
  nm. At 514 nm: 1.74752, 1.46158, 1.64759, 1.79896, 1.81384, 1.86325, 1.52747. At 588 nm: 1.74097,
  1.45845, 1.64247, 1.78466, 1.80435, 1.84658, 1.52308 (in the order of the glasses in the table).
- Diameters printed, surface by surface: 60, 60, 60, 60, 60, 60, 44.4, 30, 22, 17, 14, 14 mm.
- The object edge at 12.3 mm lands 5.997 mm from the axis; the picture circle is printed as 12.0 mm
  across. Spots at full aperture over the field: at most 0.0029, 0.0056 and 0.0050 mm rms at 488,
  514 and 588 nm; the text says that most rays lie within 0.0075 mm.
- Printed numerical apertures: 0.089 in the table and 0.088 in the text at the object, 0.176 at the
  image. 0.0885 fits 0.176 and the magnification.
- The stop is the last face of the rear pair, printed as surface "25, 74".
- The table was read by an AI from the text of the patent and traced before it was taken.
