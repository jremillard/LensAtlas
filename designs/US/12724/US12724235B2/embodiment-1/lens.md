# Miniature camera lens, 7 elements, 3.27 mm, f/1.99

- lens: US12724235B2/embodiment-1
- source: US12724235B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.27
- f_number: 1.99
- half_field_deg: 42.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces.
The focal length is 3.27 mm at f/1.99, with a half field of 42.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop |
| 2 | 1.6763 | 0.519 | 1.545 / 56.1 | element 1, asphere |
| 3 | infinity | 0.059 | air | asphere |
| 4 | infinity | -0.017 | air |  |
| 5 | 3.7771 | 0.18 | 1.686 / 18.4 | element 2, asphere |
| 6 | 1.9487 | 0.194 | air | asphere |
| 7 | infinity | 0.053 | air |  |
| 8 | 17.901 | 0.301 | 1.544 / 56 | element 3, asphere |
| 9 | 13.4478 | 0.035 | air | asphere |
| 10 | 2.8436 | 0.244 | 1.544 / 56 | element 4, asphere |
| 11 | 3.3669 | 0.244 | air | asphere |
| 12 | -3.6471 | 0.473 | 1.544 / 56 | element 5, asphere |
| 13 | 100 | 0.03 | air | asphere |
| 14 | 1.3697 | 0.345 | 1.562 / 44.6 | element 6, asphere |
| 15 | infinity | 0.262 | air | asphere |
| 16 | 1.1039 | 0.283 | 1.534 / 56 | element 7, asphere |
| 17 | 0.6482 | 0.38 | air | asphere |
| 18 | infinity | 0.21 | 1.517 / 64.2 |  |
| 19 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.4635 | 1.253195738E-01 | -7.337288869E-02 | -1.182639133E-01 | 4.004954702E-01 | -6.926971373E-01 | 5.402063224E-01 | -1.862967216E-01 |
| 3 | 0 | -1.901383801E-01 | 7.271576105E-01 | -1.649996065E+00 | 6.286308589E-01 | 5.286418891E+00 | -1.283635201E+01 | 1.223113955E+01 |
| 5 | -23.3289 | -2.274280628E-01 | 1.060915775E+00 | -2.542310645E+00 | 3.924368447E+00 | -3.382031542E+00 | 1.212527243E+00 | 0 |
| 6 | -9.15053 | -9.306703876E-03 | 3.176278114E-01 | -6.026057696E-01 | 7.310991736E-01 | -4.121370449E-01 | 1.348045468E-01 | 0 |
| 8 | 0 | -6.42679304E-03 | -7.406206705E-02 | 3.19346543E-01 | -3.553515765E+00 | 1.271324061E+01 | -2.300669407E+01 | 2.127485783E+01 |
| 9 | 0 | -8.150864312E-02 | -1.97122276E-02 | 1.041813938E+00 | -4.003333988E+00 | 6.841289298E+00 | -6.198662287E+00 | 2.949558267E+00 |
| 10 | -28.7046 | -5.608298905E-02 | -7.556466079E-01 | 3.080776483E+00 | -6.376529123E+00 | 7.15965812E+00 | -3.483896855E+00 | -5.009914866E-01 |
| 11 | -38.2316 | 1.526466042E-01 | -9.256607287E-01 | 1.823022564E+00 | -1.748563881E+00 | -9.346329931E-02 | 2.079252816E+00 | -2.18388666E+00 |
| 12 | 0 | 2.356997014E-01 | -1.170927421E-01 | -9.246652125E-01 | 2.90963323E+00 | -4.197741617E+00 | 3.240096022E+00 | -1.097959174E+00 |
| 13 | 0 | -3.926606506E-01 | -1.949705656E-01 | 1.827073211E+00 | -4.20463517E+00 | 6.110831836E+00 | -6.136518653E+00 | 4.395716279E+00 |
| 14 | -1.07579 | -2.253911945E-02 | -7.426647627E-01 | 2.464471397E+00 | -6.016826993E+00 | 1.002062131E+01 | -1.132343921E+01 | 8.769875227E+00 |
| 15 | 0 | 3.424028902E-01 | -3.740177507E-01 | -4.955445501E-01 | 1.417396925E+00 | -1.457039341E+00 | 8.47584123E-01 | -3.059506804E-01 |
| 16 | -6.10976 | -9.398149813E-01 | 8.500924099E-01 | -4.885719432E-01 | 3.371050789E-01 | -2.619035052E-01 | 1.548037893E-01 | -6.287725607E-02 |
| 17 | -3.34801 | -6.894186455E-01 | 9.955571615E-01 | -1.049528011E+00 | 8.707976226E-01 | -5.546709712E-01 | 2.63126274E-01 | -9.18172489E-02 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | -4.350251336E+00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | -7.673180118E+00 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | -5.698164788E-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 1.190532178E+00 | -3.434300103E-01 | 0 | 0 | 0 | 0 | 0 |
| 11 | 1.05115092E+00 | -2.442831165E-01 | 2.163177407E-02 | 0 | 0 | 0 | 0 |
| 12 | -1.776579113E-01 | 2.916762603E-01 | -9.504346608E-02 | 1.067844456E-02 | 0 | 0 | 0 |
| 13 | -2.267746202E+00 | 8.27416144E-01 | -2.020095258E-01 | 2.937554466E-02 | -1.907073043E-03 | 0 | 0 |
| 14 | -4.660953355E+00 | 1.667849898E+00 | -3.824986471E-01 | 5.055771701E-02 | -2.917782684E-03 | 0 | 0 |
| 15 | 6.975236333E-02 | -9.762550081E-03 | 7.644975585E-04 | -2.5596692E-05 | 0 | 0 | 0 |
| 16 | 1.760886204E-02 | -3.423307054E-03 | 4.573124756E-04 | -4.049191404E-05 | 2.192171005E-06 | -6.023517477E-08 | 4.503748935E-10 |
| 17 | 2.347652148E-02 | -4.37502974E-03 | 5.863777035E-04 | -5.497653644E-05 | 3.418073138E-06 | -1.264434218E-07 | 2.103798232E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.27 | mm | 0.0131 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.08 | mm | 0.0246 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.11 | mm | 0.0489 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -101.79 | mm | 0.814 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 28.88 | mm | 0.231 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.46 | mm | 0.0517 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.44 | mm | 0.0195 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.75 | mm | 0.03 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
