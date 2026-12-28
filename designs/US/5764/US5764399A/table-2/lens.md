# Laser scanning lens, 5 elements, 330 mm, f/66

- lens: US5764399A/table-2
- source: US5764399A
- example: table 2 of the patent
- type: laser scanning lens
- elements: 5
- surfaces: sphere, toroid or cylinder
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 330
- f_number: 66
- half_field_deg: 27.8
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
- Fields, field angle in deg, in y: 0, 13.9, 27.8.
- Wavelengths: 0.77, 0.78, 0.79 um. The main one is 0.78 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: infinity, x: 43.41 | 4 | S-BSL7 |  |
| 2 | sphere | infinity | 84.91 | air |  |
| 3 | sphere | infinity | 86.092 | air | stop |
| 4 | sphere | -492.986 | 12 | S-TIM22 |  |
| 5 | toroid | y: infinity, x: 93.437 | 11.655 | air |  |
| 6 | sphere | 931.218 | 31.146 | S-LAL14 |  |
| 7 | toroid | y: -211.607, x: -49.255 | 27.789 | air |  |
| 8 | sphere | -798.65 | 31.318 | S-PHM52 |  |
| 9 | sphere | -175.702 | 10 | air |  |
| 10 | sphere | -163.479 | 10 | S-TIH53 |  |
| 11 | sphere | -336.553 | 282.372 | air | to the image |
| 12 | sphere | infinity |  |  | image |

| material | 0.77 um | 0.78 um | 0.79 um |
|---|---|---|---|
| S-BSL7 | 1.510934 | 1.5107229 | 1.5105174 |
| S-TIM22 | 1.6359261 | 1.6355023 | 1.635093 |
| S-LAL14 | 1.6885263 | 1.6882085 | 1.6878997 |
| S-PHM52 | 1.611621 | 1.6113792 | 1.6111447 |
| S-TIH53 | 1.8255457 | 1.8248082 | 1.8240979 |

Refractive index at each wavelength, from the OHARA glasses that have the printed index and Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 330 | mm | 1.32 | printed | text |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The polygon mirror is surface 3, a flat dummy surface. The light goes straight on, without the
  fold, and the scan angle is the field angle. This is right along the scan line (y), but across it
  (x) only on the axis.
- The numbers were typed in by an AI from the patent's tables and checked by tracing rays.
- The patent gives neither the diameter of the beam nor the scan angle. The entrance pupil of 5 and the largest
  angle are assumptions. At 27.8 degrees the image height is about 160 mm.
- A second AI compared the numbers with the source and found no mistake.
