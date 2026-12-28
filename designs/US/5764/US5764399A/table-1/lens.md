# Laser scanning lens, 5 elements, 300 mm, f/60

- lens: US5764399A/table-1
- source: US5764399A
- example: table 1 of the patent
- type: laser scanning lens
- elements: 5
- surfaces: sphere, toroid or cylinder
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 300
- f_number: 60
- half_field_deg: 30.6
- wavelength_um: 0.77, 0.78, 0.79
- reading: AI

## Description

An f-theta lens for a laser printer at 780 nm with toric and cylindrical surfaces, from the patent
"Scanning lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Toroid: the first radius is in the YZ plane, the second in the XZ plane. "infinity" in one of them
  is a cylinder.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter 5.
- Fields, field angle in deg, in y: 0, 15.3, 30.6.
- Wavelengths: 0.77, 0.78, 0.79 um. The main one is 0.78 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: infinity, x: 43.41 | 4 | S-BSL7 |  |
| 2 | sphere | infinity | 84.91 | air |  |
| 3 | sphere | infinity | 95 | air | stop |
| 4 | sphere | -578.37 | 15.335 | S-TIM2 |  |
| 5 | toroid | y: infinity, x: 71.395 | 4 | air |  |
| 6 | sphere | 1217.997 | 30 | S-BSM16 |  |
| 7 | sphere | -173.805 | 1.79 | air |  |
| 8 | sphere | infinity | 20.175 | S-LAL18 |  |
| 9 | toroid | y: -269.029, x: -51.338 | 8.67 | air |  |
| 10 | sphere | -212.56 | 10 | S-TIH14 |  |
| 11 | sphere | -758.178 | 275.419 | air | to the image |
| 12 | sphere | infinity |  |  | image |

| material | 0.77 um | 0.78 um | 0.79 um |
|---|---|---|---|
| S-BSL7 | 1.510934 | 1.5107229 | 1.5105174 |
| S-TIM2 | 1.6094527 | 1.6090681 | 1.6086962 |
| S-BSM16 | 1.6136332 | 1.6133735 | 1.6131211 |
| S-LAL18 | 1.7203985 | 1.7200636 | 1.7197382 |
| S-TIH14 | 1.7446238 | 1.7440176 | 1.7434333 |

Refractive index at each wavelength, from the OHARA glasses that have the printed index and Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 300 | mm | 1.2 | printed | text |
| lateral_0p77 | lateral color | 0.77 um, 30.6 deg, relative to 0.78 um | -0.012 | mm | 0.003 | plot | figure 2B, read from the plot |
| lateral_0p79 | lateral color | 0.79 um, 30.6 deg, relative to 0.78 um | 0.011 | mm | 0.003 | plot | figure 2B, read from the plot |
| linearity_10 | image height minus 300 mm times the scan angle in radians | 0.78 um, 10 deg | -0.05 | mm | 0.02 | plot | figure 2A, read from the plot |
| linearity_24p5 | image height minus 300 mm times the scan angle in radians | 0.78 um, 24.5 deg | 0.04 | mm | 0.02 | plot | figure 2A, read from the plot |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The polygon mirror is surface 3, a flat dummy surface. The light goes straight on, without the
  fold, and the scan angle is the field angle. This is right along the scan line (y), but across it
  (x) only on the axis.
- The patent does not define its linearity error. The usual definition is used: the deviation from the
  focal length times the scan angle, with the printed focal length of 300.
- The numbers were typed in by an AI from the patent's tables and checked by tracing rays.
- The patent gives neither the diameter of the beam nor the scan angle. The entrance pupil of 5 and the largest
  angle are assumptions. At 30.6 degrees the image height is about 160 mm.
- A second AI compared the numbers with the table of the source and found no mistake. It had no copy of figure 2,
  so the values from that plot were not read again.
